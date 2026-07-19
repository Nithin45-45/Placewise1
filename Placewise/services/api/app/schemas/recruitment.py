from datetime import datetime

from pydantic import BaseModel, Field


class RecruiterProfileUpsert(BaseModel):
    company_name: str
    website: str | None = None
    industry: str | None = None
    about: str | None = None
    hiring_locations: list[str] = Field(default_factory=list)


class JobCreateRequest(BaseModel):
    title: str
    description: str
    location: str
    employment_type: str = "Full-time"
    compensation_lpa: float = 0.0
    required_skills: list[str] = Field(default_factory=list)
    min_cgpa: float = 0.0
    eligible_branches: list[str] = Field(default_factory=list)
    application_deadline: datetime


class ApplicationCreateRequest(BaseModel):
    job_id: str
    cover_letter: str | None = None


class PlacementDriveCreateRequest(BaseModel):
    title: str
    job_id: str | None = None
    min_cgpa: float = 0.0
    eligible_branches: list[str] = Field(default_factory=list)
    eligible_skills: list[str] = Field(default_factory=list)
    last_date: datetime


class ShortlistRequest(BaseModel):
    job_id: str
    limit: int = 20


class CandidateScore(BaseModel):
    student_id: str
    full_name: str
    score: float
    reason: str


class InterviewScheduleRequest(BaseModel):
    application_id: str
    scheduled_at: datetime
    mode: str = "virtual"
    panel_name: str | None = None


class OfferLetterRequest(BaseModel):
    application_id: str
    offered_ctc: float
    offer_letter_url: str | None = None


class ChatbotRequest(BaseModel):
    question: str


class ChatbotResponse(BaseModel):
    answer: str
    suggestions: list[str]

