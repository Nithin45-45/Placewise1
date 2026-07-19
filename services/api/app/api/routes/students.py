from fastapi import APIRouter, Depends, File, UploadFile

from app.api.deps import get_database_dependency, require_roles
from app.models.documents import Role
from app.schemas.student import MockInterviewRequest, ResumeScoreRequest, StudentProfileUpsert
from app.services.student_service import StudentService
from app.utils.serialization import serialize_mongo

router = APIRouter(prefix="/students", tags=["students"])


@router.get("/me")
async def get_my_profile(
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    return serialize_mongo(await service.get_student(current_user["id"]))


@router.put("/me")
async def upsert_my_profile(
    payload: StudentProfileUpsert,
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    return serialize_mongo(await service.upsert_profile(current_user["id"], payload))


@router.post("/me/resume/upload")
async def upload_resume(
    resume: UploadFile = File(...),
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    return serialize_mongo(await service.upload_resume(current_user["id"], resume))


@router.post("/me/resume/score")
async def score_resume(
    payload: ResumeScoreRequest,
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    return await service.score_resume(current_user["id"], payload.job_description)


@router.get("/me/recommendations")
async def recommendations(
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    return serialize_mongo(await service.get_job_recommendations(current_user["id"]))


@router.get("/me/readiness")
async def readiness(
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    student = await service.get_student(current_user["id"])
    readiness_score, probability, strengths, recommendations = await service.compute_readiness(student)
    return {
        "readiness_score": readiness_score,
        "predicted_success_probability": probability,
        "strengths": strengths,
        "recommendations": recommendations
    }


@router.post("/me/mock-interview")
async def mock_interview(
    payload: MockInterviewRequest,
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database_dependency)
):
    service = StudentService(database)
    return await service.mock_interview(current_user["id"], payload.target_role, payload.answer)

