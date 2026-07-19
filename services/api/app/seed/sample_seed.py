from datetime import datetime, timedelta, timezone

from app.core.security import hash_password
from app.models.documents import (
    JobDocument,
    RecruiterDocument,
    Role,
    StudentDocument,
    UserDocument
)


async def seed_demo_data(database) -> None:
    if await database["users"].count_documents({}) > 0:
        return

    student_user = UserDocument(
        email="student@placewise.dev",
        full_name="Aarav Sharma",
        role=Role.student,
        password_hash=hash_password("password123")
    )
    recruiter_user = UserDocument(
        email="recruiter@placewise.dev",
        full_name="Blue Orbit Labs",
        role=Role.recruiter,
        password_hash=hash_password("password123")
    )
    officer_user = UserDocument(
        email="officer@placewise.dev",
        full_name="Placement Cell",
        role=Role.placement_officer,
        password_hash=hash_password("password123")
    )

    await database["users"].insert_many(
        [student_user.model_dump(), recruiter_user.model_dump(), officer_user.model_dump()]
    )

    student = StudentDocument(
        user_id=student_user.id,
        full_name=student_user.full_name,
        cgpa=8.6,
        skills=["python", "fastapi", "react", "mongodb", "sql", "docker"],
        target_roles=["backend engineer", "ml engineer"],
        projects=[
            {
                "title": "AI Placement Predictor",
                "description": "Built a full-stack placement analytics and prediction system.",
                "tech_stack": ["Python", "FastAPI", "MongoDB"]
            }
        ],
        certifications=[
            {
                "name": "AWS Cloud Foundations",
                "issuer": "AWS Academy"
            }
        ],
        readiness_score=84,
        predicted_success_probability=81
    )
    recruiter = RecruiterDocument(
        user_id=recruiter_user.id,
        company_name="Blue Orbit Labs",
        industry="Product Engineering",
        hiring_locations=["Bengaluru", "Hyderabad"]
    )
    job = JobDocument(
        recruiter_id=recruiter_user.id,
        officer_id=officer_user.id,
        title="Graduate Software Engineer",
        description="Build backend services using Python, FastAPI, MongoDB, and modern cloud tooling.",
        location="Bengaluru",
        compensation_lpa=8.5,
        required_skills=["python", "fastapi", "mongodb", "sql", "docker"],
        min_cgpa=7.5,
        eligible_branches=["CSE", "IT"],
        application_deadline=datetime.now(timezone.utc) + timedelta(days=14)
    )

    await database["students"].insert_one(student.model_dump())
    await database["recruiters"].insert_one(recruiter.model_dump())
    await database["jobs"].insert_one(job.model_dump())
