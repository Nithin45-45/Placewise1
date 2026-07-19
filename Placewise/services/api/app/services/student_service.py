from datetime import datetime, timezone
from pathlib import Path

from fastapi import HTTPException, UploadFile, status

from app.ai.career_recommendation import recommend_skill_gaps
from app.ai.chatbot import answer_query
from app.ai.job_matching import compute_ats_score, compute_job_match
from app.ai.placement_prediction import predict_success_probability
from app.ai.resume_parser import extract_text_from_pdf_bytes, parse_resume_text
from app.core.config import settings


class StudentService:
    def __init__(self, database) -> None:
        self.database = database

    async def get_student(self, user_id: str) -> dict:
        student = await self.database["students"].find_one({"user_id": user_id})
        if not student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student profile not found.")
        return student

    async def upsert_profile(self, user_id: str, payload) -> dict:
        student = await self.get_student(user_id)
        update = payload.model_dump()
        readiness, probability, _, recommendations = await self.compute_readiness(student | update)
        update["readiness_score"] = readiness
        update["predicted_success_probability"] = probability
        update["updated_at"] = datetime.now(timezone.utc)
        await self.database["students"].update_one({"user_id": user_id}, {"$set": update})
        student.update(update)
        student["recommendations"] = recommendations
        return student

    async def upload_resume(self, user_id: str, resume: UploadFile) -> dict:
        student = await self.get_student(user_id)
        file_bytes = await resume.read()
        text = extract_text_from_pdf_bytes(file_bytes)
        parsed = parse_resume_text(text)

        upload_dir = Path(settings.resume_upload_dir)
        upload_dir.mkdir(parents=True, exist_ok=True)
        filename = f"{student['id']}_{resume.filename or 'resume.pdf'}"
        file_path = upload_dir / filename
        file_path.write_bytes(file_bytes)

        update = {
            "resume_url": str(file_path).replace("\\", "/"),
            "resume_text": text,
            "parsed_resume": parsed,
            "skills": sorted(set(student.get("skills", []) + parsed.get("skills", []))),
            "updated_at": datetime.now(timezone.utc)
        }
        await self.database["students"].update_one({"user_id": user_id}, {"$set": update})
        student.update(update)
        return student

    async def score_resume(self, user_id: str, job_description: str) -> dict:
        student = await self.get_student(user_id)
        resume_text = student.get("resume_text") or " ".join(student.get("skills", []))
        parsed_resume = student.get("parsed_resume") or parse_resume_text(resume_text)
        score, missing = compute_ats_score(parsed_resume.get("keywords", []), job_description)
        return {
            "overall_score": score,
            "extracted_skills": parsed_resume.get("skills", []),
            "missing_keywords": missing,
            "summary": f"Resume aligns with the role at {score}% and is missing {len(missing)} meaningful keywords."
        }

    async def get_job_recommendations(self, user_id: str) -> list[dict]:
        student = await self.get_student(user_id)
        jobs_cursor = self.database["jobs"].find({"status": "published"}).sort("application_deadline", 1)
        jobs = await jobs_cursor.to_list(length=20)

        ranked = []
        projects_text = " ".join(project.get("description", "") for project in student.get("projects", []))
        for job in jobs:
            match_score = compute_job_match(student.get("skills", []), projects_text, job["description"], job.get("required_skills", []))
            if student.get("branch") not in job.get("eligible_branches", []) and job.get("eligible_branches"):
                match_score -= 10
            if student.get("cgpa", 0) < job.get("min_cgpa", 0):
                match_score -= 15
            ranked.append({**job, "match_score": round(max(match_score, 0), 2)})

        ranked.sort(key=lambda item: item["match_score"], reverse=True)
        return ranked[:8]

    async def compute_readiness(self, student: dict) -> tuple[float, float, list[str], list[str]]:
        interviews = await self.database["interviews"].find({"student_id": student["id"]}).to_list(length=50)
        avg_interview_score = 0.0
        if interviews:
            avg_interview_score = sum(item.get("score", 0.0) for item in interviews) / len(interviews)

        ats_score = 0.0
        if student.get("parsed_resume"):
            ats_score = min(len(student["parsed_resume"].get("skills", [])) * 12, 100)

        probability = predict_success_probability(
            cgpa=student.get("cgpa", 0.0),
            skills_count=len(student.get("skills", [])),
            projects_count=len(student.get("projects", [])),
            certifications_count=len(student.get("certifications", [])),
            interview_score=avg_interview_score,
            ats_score=ats_score
        )
        readiness = round((probability * 0.65) + (min(len(student.get("skills", [])) * 4, 35)), 2)

        strengths = [
            f"CGPA {student.get('cgpa', 0):.2f}",
            f"{len(student.get('skills', []))} mapped skills",
            f"{len(student.get('projects', []))} listed projects"
        ]
        recommendations = [
            f"Add measurable outcomes to {project.get('title', 'a project')}" for project in student.get("projects", [])[:2]
        ]
        recommendations.extend(
            [gap["course"] for gap in recommend_skill_gaps(student.get("skills", []), student.get("target_roles", []))[:3]]
        )
        return min(readiness, 100), probability, strengths, recommendations[:5]

    async def mock_interview(self, user_id: str, target_role: str, answer: str) -> dict:
        student = await self.get_student(user_id)
        answer_length_score = min(len(answer.split()) * 2, 50)
        keyword_score = min(
            sum(1 for skill in student.get("skills", []) if skill.lower() in answer.lower()) * 8,
            50
        )
        score = round(answer_length_score + keyword_score, 2)
        feedback = [
            "Open with the problem, then explain the approach, trade-offs, and outcome.",
            "Use concrete examples from your projects to show ownership and measurable impact."
        ]
        if "index" not in answer.lower():
            feedback.append("Mention indexing or query optimization when discussing backend performance.")

        return {
            "score": min(score, 100),
            "feedback": feedback,
            "next_question": f"What trade-offs would you consider when designing a {target_role} system for scale?"
        }

    async def chatbot(self, user_id: str, question: str) -> dict:
        student = await self.get_student(user_id)
        return answer_query(question, {"skills": student.get("skills", [])})

