from datetime import datetime, timezone
from enum import Enum
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, EmailStr, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Role(str, Enum):
    student = "student"
    placement_officer = "placement_officer"
    recruiter = "recruiter"


class BaseDocument(BaseModel):
    id: str = Field(default_factory=lambda: uuid4().hex)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)

    model_config = ConfigDict(from_attributes=True)


class UserDocument(BaseDocument):
    email: EmailStr
    full_name: str
    role: Role
    password_hash: str
    phone: str | None = None
    is_active: bool = True


class ProjectEntry(BaseModel):
    title: str
    description: str
    tech_stack: list[str] = Field(default_factory=list)


class CertificationEntry(BaseModel):
    name: str
    issuer: str


class StudentDocument(BaseDocument):
    user_id: str
    full_name: str
    course: str = "B.Tech"
    branch: str = "CSE"
    batch: int = 2026
    cgpa: float = 0.0
    skills: list[str] = Field(default_factory=list)
    projects: list[ProjectEntry] = Field(default_factory=list)
    certifications: list[CertificationEntry] = Field(default_factory=list)
    target_roles: list[str] = Field(default_factory=list)
    resume_url: str | None = None
    resume_text: str | None = None
    parsed_resume: dict = Field(default_factory=dict)
    readiness_score: float = 0.0
    predicted_success_probability: float = 0.0
    application_count: int = 0


class RecruiterDocument(BaseDocument):
    user_id: str
    company_name: str
    website: str | None = None
    industry: str | None = None
    about: str | None = None
    hiring_locations: list[str] = Field(default_factory=list)


class JobDocument(BaseDocument):
    recruiter_id: str
    officer_id: str | None = None
    title: str
    description: str
    location: str
    employment_type: str = "Full-time"
    compensation_lpa: float = 0.0
    required_skills: list[str] = Field(default_factory=list)
    min_cgpa: float = 0.0
    eligible_branches: list[str] = Field(default_factory=list)
    application_deadline: datetime
    status: Literal["draft", "published", "closed"] = "published"


class ApplicationDocument(BaseDocument):
    student_id: str
    job_id: str
    recruiter_id: str
    officer_id: str | None = None
    status: Literal["applied", "shortlisted", "interview", "offered", "rejected"] = "applied"
    cover_letter: str | None = None
    match_score: float = 0.0
    ats_score: float = 0.0
    interview_score: float = 0.0
    notes: list[str] = Field(default_factory=list)


class InterviewDocument(BaseDocument):
    application_id: str
    student_id: str
    recruiter_id: str
    scheduled_at: datetime
    mode: str = "virtual"
    panel_name: str | None = None
    feedback: str | None = None
    score: float = 0.0
    status: Literal["scheduled", "completed", "cancelled"] = "scheduled"


class PlacementResultDocument(BaseDocument):
    application_id: str
    student_id: str
    job_id: str
    result_status: Literal["offered", "accepted", "rejected", "joined"] = "offered"
    offered_ctc: float = 0.0
    offer_letter_url: str | None = None


class PlacementDriveDocument(BaseDocument):
    officer_id: str
    title: str
    job_id: str | None = None
    min_cgpa: float = 0.0
    eligible_branches: list[str] = Field(default_factory=list)
    eligible_skills: list[str] = Field(default_factory=list)
    last_date: datetime
    status: Literal["draft", "published", "closed"] = "published"


class NotificationDocument(BaseDocument):
    user_id: str
    title: str
    body: str
    channel: Literal["in-app", "email"] = "in-app"
    is_read: bool = False

