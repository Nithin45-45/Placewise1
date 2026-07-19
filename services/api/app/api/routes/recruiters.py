from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.db.mongodb import get_database
from app.models.documents import Role
from app.schemas.recruitment import RecruiterProfileUpsert, ShortlistRequest
from app.services.recruitment_service import RecruitmentService
from app.utils.serialization import serialize_mongo

router = APIRouter(prefix="/recruiters", tags=["recruiters"])


@router.put("/me")
async def upsert_recruiter_profile(
    payload: RecruiterProfileUpsert,
    current_user: dict = Depends(require_roles(Role.recruiter)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return serialize_mongo(await service.upsert_recruiter_profile(current_user["id"], payload))


@router.get("/discover-candidates")
async def discover_candidates(
    job_id: str,
    limit: int = 20,
    current_user: dict = Depends(require_roles(Role.recruiter)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.shortlist_students(job_id, limit=limit)


@router.post("/rankings")
async def candidate_rankings(
    payload: ShortlistRequest,
    current_user: dict = Depends(require_roles(Role.recruiter)),
    database=Depends(get_database)
):
    service = RecruitmentService(database)
    return await service.shortlist_students(payload.job_id, limit=payload.limit)

