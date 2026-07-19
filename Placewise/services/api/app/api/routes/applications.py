from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.db.mongodb import get_database
from app.models.documents import Role
from app.schemas.recruitment import ApplicationCreateRequest, InterviewScheduleRequest, OfferLetterRequest
from app.services.recruitment_service import RecruitmentService
from app.services.student_service import StudentService
from app.utils.serialization import serialize_mongo

router = APIRouter(prefix="/applications", tags=["applications"])


@router.post("")
async def apply_to_job(
    payload: ApplicationCreateRequest,
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database)
):
    student_service = StudentService(database)
    student = await student_service.get_student(current_user["id"])
    recruitment_service = RecruitmentService(database)
    return await recruitment_service.apply_to_job(student["id"], payload)


@router.get("/me")
async def my_applications(
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database)
):
    student_service = StudentService(database)
    student = await student_service.get_student(current_user["id"])
    applications = await database["applications"].find({"student_id": student["id"]}).sort("created_at", -1).to_list(length=100)
    return serialize_mongo(applications)


@router.post("/interviews/schedule")
async def schedule_interview(
    payload: InterviewScheduleRequest,
    current_user: dict = Depends(require_roles(Role.recruiter, Role.placement_officer)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.schedule_interview(payload)


@router.post("/offers")
async def create_offer(
    payload: OfferLetterRequest,
    current_user: dict = Depends(require_roles(Role.recruiter, Role.placement_officer)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.create_offer(payload)

