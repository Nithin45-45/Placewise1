from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.core.security import create_access_token, hash_password, verify_password
from app.models.documents import RecruiterDocument, Role, StudentDocument, UserDocument
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserPublic


class AuthService:
    def __init__(self, database) -> None:
        self.database = database

    async def register(self, payload: RegisterRequest) -> TokenResponse:
        existing_user = await self.database["users"].find_one({"email": payload.email})
        if existing_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="A user with this email already exists.")

        user = UserDocument(
            email=payload.email,
            full_name=payload.full_name,
            role=payload.role,
            password_hash=hash_password(payload.password)
        )
        await self.database["users"].insert_one(user.model_dump())

        if payload.role == Role.student:
            student = StudentDocument(user_id=user.id, full_name=payload.full_name)
            await self.database["students"].insert_one(student.model_dump())
        elif payload.role == Role.recruiter:
            recruiter = RecruiterDocument(user_id=user.id, company_name=f"{payload.full_name} Company")
            await self.database["recruiters"].insert_one(recruiter.model_dump())

        token = create_access_token(user.id, user.role.value)
        return TokenResponse(
            access_token=token,
            user=UserPublic(id=user.id, email=user.email, full_name=user.full_name, role=user.role)
        )

    async def login(self, payload: LoginRequest) -> TokenResponse:
        user = await self.database["users"].find_one({"email": payload.email})
        if not user or not verify_password(payload.password, user["password_hash"]):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")

        await self.database["users"].update_one(
            {"id": user["id"]},
            {"$set": {"updated_at": datetime.now(timezone.utc)}}
        )
        token = create_access_token(user["id"], user["role"])
        return TokenResponse(
            access_token=token,
            user=UserPublic(id=user["id"], email=user["email"], full_name=user["full_name"], role=user["role"])
        )

