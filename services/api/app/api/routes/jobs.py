from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.db.mongodb import get_database
from app.models.documents import Role
from app.schemas.recruitment import JobCreateRequest
from app.services.recruitment_service import RecruitmentService
from app.utils.serialization import serialize_mongo

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("")
async def list_jobs(
    search: str | None = None,
    branch: str | None = None,
    min_cgpa: float | None = None,
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return serialize_mongo(await service.list_jobs(search, branch, min_cgpa))


@router.post("")
async def create_job(
    payload: JobCreateRequest,
    current_user: dict = Depends(require_roles(Role.recruiter)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.create_job(current_user["id"], payload)
