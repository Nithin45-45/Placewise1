from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.db.mongodb import get_database
from app.models.documents import Role
from app.services.recruitment_service import RecruitmentService

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/overview")
async def overview(
    current_user: dict = Depends(require_roles(Role.placement_officer, Role.recruiter)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.get_analytics()

