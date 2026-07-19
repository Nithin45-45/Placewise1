from app.models.documents import NotificationDocument
from app.realtime.manager import manager
from app.services.email_service import send_email


async def create_notification(database, user_id: str, title: str, body: str, email: str | None = None) -> dict:
    notification = NotificationDocument(user_id=user_id, title=title, body=body)
    await database["notifications"].insert_one(notification.model_dump())
    await manager.send_personal_message(user_id, {"type": "notification", "payload": notification.model_dump(mode="json")})
    if email:
        await send_email(email, title, body)
    return notification.model_dump(mode="json")

