from fastapi import APIRouter, Depends

from app.api.deps import get_current_user, get_database_dependency
from app.schemas.auth import LoginRequest, RegisterRequest
from app.services.auth_service import AuthService
from app.utils.serialization import serialize_mongo

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register(payload: RegisterRequest, database=Depends(get_database_dependency)):
    service = AuthService(database)
    return await service.register(payload)


@router.post("/login")
async def login(payload: LoginRequest, database=Depends(get_database_dependency)):
    service = AuthService(database)
    return await service.login(payload)


@router.get("/me")
async def me(current_user: dict = Depends(get_current_user)):
    return serialize_mongo(current_user)
