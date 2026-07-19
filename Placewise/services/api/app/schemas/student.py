from pydantic import BaseModel, Field

from app.models.documents import CertificationEntry, ProjectEntry


class StudentProfileUpsert(BaseModel):
    full_name: str
    course: str
    branch: str
    batch: int
    cgpa: float
    skills: list[str] = Field(default_factory=list)
    projects: list[ProjectEntry] = Field(default_factory=list)
    certifications: list[CertificationEntry] = Field(default_factory=list)
    target_roles: list[str] = Field(default_factory=list)


class ResumeScoreRequest(BaseModel):
    job_title: str
    job_description: str


class ResumeScoreResponse(BaseModel):
    overall_score: float
    extracted_skills: list[str]
    missing_keywords: list[str]
    summary: str


class ReadinessResponse(BaseModel):
    readiness_score: float
    predicted_success_probability: float
    strengths: list[str]
    recommendations: list[str]


class MockInterviewRequest(BaseModel):
    target_role: str
    answer: str


class MockInterviewResponse(BaseModel):
    score: float
    feedback: list[str]
    next_question: str

