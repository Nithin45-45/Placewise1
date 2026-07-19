from pydantic import BaseModel, EmailStr

from app.models.documents import Role


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: Role


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserPublic(BaseModel):
    id: str
    email: EmailStr
    full_name: str
    role: Role


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic

