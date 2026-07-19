from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.db.mongodb import get_database
from app.models.documents import Role
from app.schemas.recruitment import ChatbotRequest
from app.services.student_service import StudentService

router = APIRouter(prefix="/chatbot", tags=["chatbot"])


@router.post("/ask")
async def ask_question(
    payload: ChatbotRequest,
    current_user: dict = Depends(require_roles(Role.student)),
    database=Depends(get_database)
):
    service = StudentService(database)
    return await service.chatbot(current_user["id"], payload.question)

