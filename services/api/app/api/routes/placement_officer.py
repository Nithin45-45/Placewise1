from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.db.mongodb import get_database
from app.models.documents import Role
from app.schemas.recruitment import PlacementDriveCreateRequest, ShortlistRequest
from app.services.notification_service import create_notification
from app.services.recruitment_service import RecruitmentService
from app.utils.serialization import serialize_mongo

router = APIRouter(prefix="/officer", tags=["placement-officer"])


@router.get("/students")
async def list_students(
    search: str | None = None,
    branch: str | None = None,
    current_user: dict = Depends(require_roles(Role.placement_officer)),
    database=Depends(get_database)
):
    filters: dict = {}
    if branch:
        filters["branch"] = branch
    students = await database["students"].find(filters).sort("cgpa", -1).to_list(length=300)
    if search:
        lowered = search.lower()
        students = [student for student in students if lowered in student.get("full_name", "").lower()]
    return serialize_mongo(students)


@router.post("/drives")
async def create_drive(
    payload: PlacementDriveCreateRequest,
    current_user: dict = Depends(require_roles(Role.placement_officer)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.create_drive(current_user["id"], payload)


@router.post("/shortlist")
async def shortlist_candidates(
    payload: ShortlistRequest,
    current_user: dict = Depends(require_roles(Role.placement_officer)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.shortlist_students(payload.job_id, payload.limit)


@router.get("/analytics")
async def officer_analytics(
    current_user: dict = Depends(require_roles(Role.placement_officer)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.get_analytics()


@router.get("/reports/export")
async def export_report(
    current_user: dict = Depends(require_roles(Role.placement_officer)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    analytics = await service.get_analytics()
    students = await database["students"].find({}).to_list(length=300)
    return {"analytics": analytics, "students": serialize_mongo(students)}


@router.post("/notifications")
async def send_notification(
    user_id: str,
    title: str,
    body: str,
    current_user: dict = Depends(require_roles(Role.placement_officer)),
    database=Depends(get_database)
):
    recipient = await database["users"].find_one({"id": user_id})
    email = recipient.get("email") if recipient else None
    return await create_notification(database, user_id, title, body, email)

