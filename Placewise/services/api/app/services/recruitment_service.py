from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.ai.job_matching import compute_job_match
from app.models.documents import (
    ApplicationDocument,
    InterviewDocument,
    JobDocument,
    PlacementDriveDocument,
    PlacementResultDocument,
    RecruiterDocument
)
from app.services.notification_service import create_notification


class RecruitmentService:
    def __init__(self, database) -> None:
        self.database = database

    async def upsert_recruiter_profile(self, user_id: str, payload) -> dict:
        existing = await self.database["recruiters"].find_one({"user_id": user_id})
        if existing:
            await self.database["recruiters"].update_one(
                {"user_id": user_id},
                {"$set": {**payload.model_dump(), "updated_at": datetime.now(timezone.utc)}}
            )
            existing.update(payload.model_dump())
            return existing

        recruiter = RecruiterDocument(user_id=user_id, **payload.model_dump())
        await self.database["recruiters"].insert_one(recruiter.model_dump())
        return recruiter.model_dump(mode="json")

    async def create_job(self, user_id: str, payload, officer_id: str | None = None) -> dict:
        job = JobDocument(recruiter_id=user_id, officer_id=officer_id, **payload.model_dump())
        await self.database["jobs"].insert_one(job.model_dump())
        return job.model_dump(mode="json")

    async def list_jobs(self, search: str | None = None, branch: str | None = None, min_cgpa: float | None = None) -> list[dict]:
        filters: dict = {"status": "published"}
        if branch:
            filters["eligible_branches"] = branch
        if min_cgpa is not None:
            filters["min_cgpa"] = {"$lte": min_cgpa}

        jobs = await self.database["jobs"].find(filters).sort("application_deadline", 1).to_list(length=100)
        if search:
            lowered = search.lower()
            jobs = [
                job for job in jobs
                if lowered in job["title"].lower() or lowered in job["description"].lower()
            ]
        return jobs

    async def apply_to_job(self, student_id: str, payload) -> dict:
        existing = await self.database["applications"].find_one({"student_id": student_id, "job_id": payload.job_id})
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Student has already applied to this job.")

        job = await self.database["jobs"].find_one({"id": payload.job_id})
        student = await self.database["students"].find_one({"id": student_id})
        if not job or not student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student or job not found.")

        project_text = " ".join(project.get("description", "") for project in student.get("projects", []))
        match_score = compute_job_match(student.get("skills", []), project_text, job["description"], job.get("required_skills", []))
        ats_score = min(len(student.get("parsed_resume", {}).get("skills", [])) * 12, 100)

        application = ApplicationDocument(
            student_id=student_id,
            job_id=job["id"],
            recruiter_id=job["recruiter_id"],
            officer_id=job.get("officer_id"),
            cover_letter=payload.cover_letter,
            match_score=match_score,
            ats_score=ats_score
        )
        await self.database["applications"].insert_one(application.model_dump())
        await self.database["students"].update_one({"id": student_id}, {"$inc": {"application_count": 1}})

        recruiter_user = await self.database["users"].find_one({"id": job["recruiter_id"]})
        if recruiter_user:
            await create_notification(
                self.database,
                recruiter_user["id"],
                "New application received",
                f"{student['full_name']} applied for {job['title']}.",
                recruiter_user.get("email")
            )

        return application.model_dump(mode="json")

    async def shortlist_students(self, job_id: str, limit: int = 20) -> list[dict]:
        job = await self.database["jobs"].find_one({"id": job_id})
        if not job:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found.")

        students = await self.database["students"].find(
            {
                "cgpa": {"$gte": job.get("min_cgpa", 0)},
                "$or": [
                    {"branch": {"$in": job.get("eligible_branches", [])}},
                    {"branch": {"$exists": True}} if not job.get("eligible_branches") else {"branch": {"$in": job.get("eligible_branches", [])}}
                ]
            }
        ).to_list(length=500)

        shortlist = []
        for student in students:
            project_text = " ".join(project.get("description", "") for project in student.get("projects", []))
            score = compute_job_match(student.get("skills", []), project_text, job["description"], job.get("required_skills", []))
            score = round((score * 0.55) + (student.get("predicted_success_probability", 0) * 0.3) + (student.get("readiness_score", 0) * 0.15), 2)
            shortlist.append(
                {
                    "student_id": student["id"],
                    "full_name": student["full_name"],
                    "score": score,
                    "reason": "Ranked on skills, profile depth, readiness, and predicted placement success."
                }
            )

        shortlist.sort(key=lambda item: item["score"], reverse=True)
        return shortlist[:limit]

    async def schedule_interview(self, payload) -> dict:
        application = await self.database["applications"].find_one({"id": payload.application_id})
        if not application:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found.")

        interview = InterviewDocument(
            application_id=application["id"],
            student_id=application["student_id"],
            recruiter_id=application["recruiter_id"],
            scheduled_at=payload.scheduled_at,
            mode=payload.mode,
            panel_name=payload.panel_name
        )
        await self.database["interviews"].insert_one(interview.model_dump())
        await self.database["applications"].update_one({"id": application["id"]}, {"$set": {"status": "interview"}})

        student_user = await self.database["students"].find_one({"id": application["student_id"]})
        if student_user:
            linked_user = await self.database["users"].find_one({"id": student_user["user_id"]})
            if linked_user:
                await create_notification(
                    self.database,
                    linked_user["id"],
                    "Interview scheduled",
                    f"Your interview is scheduled for {payload.scheduled_at.isoformat()}.",
                    linked_user.get("email")
                )
        return interview.model_dump(mode="json")

    async def create_offer(self, payload) -> dict:
        application = await self.database["applications"].find_one({"id": payload.application_id})
        if not application:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found.")

        result = PlacementResultDocument(
            application_id=application["id"],
            student_id=application["student_id"],
            job_id=application["job_id"],
            offered_ctc=payload.offered_ctc,
            offer_letter_url=payload.offer_letter_url
        )
        await self.database["placement_results"].insert_one(result.model_dump())
        await self.database["applications"].update_one({"id": application["id"]}, {"$set": {"status": "offered"}})
        return result.model_dump(mode="json")

    async def create_drive(self, officer_id: str, payload) -> dict:
        drive = PlacementDriveDocument(officer_id=officer_id, **payload.model_dump())
        await self.database["placement_drives"].insert_one(drive.model_dump())
        return drive.model_dump(mode="json")

    async def get_analytics(self) -> dict:
        students = await self.database["students"].count_documents({})
        jobs = await self.database["jobs"].count_documents({"status": "published"})
        applications = await self.database["applications"].count_documents({})
        offers = await self.database["placement_results"].count_documents({"result_status": {"$in": ["offered", "accepted", "joined"]}})

        pipeline = {
            "applied": await self.database["applications"].count_documents({"status": "applied"}),
            "shortlisted": await self.database["applications"].count_documents({"status": "shortlisted"}),
            "interview": await self.database["applications"].count_documents({"status": "interview"}),
            "offered": await self.database["applications"].count_documents({"status": "offered"})
        }

        branch_distribution: dict[str, int] = {}
        for student in await self.database["students"].find({}, {"branch": 1}).to_list(length=5000):
            branch = student.get("branch", "Unknown")
            branch_distribution[branch] = branch_distribution.get(branch, 0) + 1

        return {
            "kpis": [
                {"label": "Students", "value": str(students), "delta": "+14%"},
                {"label": "Open Jobs", "value": str(jobs), "delta": "+9%"},
                {"label": "Applications", "value": str(applications), "delta": "+21%"},
                {"label": "Offers", "value": str(offers), "delta": "+11%"}
            ],
            "pipeline": pipeline,
            "branch_distribution": branch_distribution
        }
