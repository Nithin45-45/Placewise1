from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Query, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.routes import analytics, applications, auth, chatbot, jobs, placement_officer, recruiters, students
from app.core.config import settings
from app.core.security import decode_access_token
from app.db.indexes import ensure_indexes
from app.db.mongodb import mongodb
from app.realtime.manager import manager
from app.seed.sample_seed import seed_demo_data


@asynccontextmanager
async def lifespan(_: FastAPI):
    upload_dir = Path(settings.resume_upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)

    try:
        await mongodb.connect()
        database = mongodb.get_database()
        await ensure_indexes(database)
        await seed_demo_data(database)
    except Exception:
        # Allow the API to start for health checks even when MongoDB is not available.
        # The database-backed routes will fail fast with a clear error when invoked.
        pass

    yield

    try:
        await mongodb.disconnect()
    except Exception:
        pass


app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.mount("/uploads", StaticFiles(directory=settings.resume_upload_dir), name="uploads")

app.include_router(auth.router, prefix=settings.api_v1_prefix)
app.include_router(students.router, prefix=settings.api_v1_prefix)
app.include_router(recruiters.router, prefix=settings.api_v1_prefix)
app.include_router(jobs.router, prefix=settings.api_v1_prefix)
app.include_router(applications.router, prefix=settings.api_v1_prefix)
app.include_router(placement_officer.router, prefix=settings.api_v1_prefix)
app.include_router(analytics.router, prefix=settings.api_v1_prefix)
app.include_router(chatbot.router, prefix=settings.api_v1_prefix)


@app.get("/")
async def root():
    return {"message": "Placewise API is running.", "docs": "/docs"}


@app.get(f"{settings.api_v1_prefix}/health")
async def health():
    return {"status": "ok"}


@app.websocket(f"{settings.api_v1_prefix}/ws/notifications/{{user_id}}")
async def notification_socket(user_id: str, websocket: WebSocket, token: str = Query(...)):
    try:
        payload = decode_access_token(token)
    except ValueError:
        await websocket.close(code=1008)
        return

    if payload.get("sub") != user_id:
        await websocket.close(code=1008)
        return

    await manager.connect(user_id, websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(user_id, websocket)
