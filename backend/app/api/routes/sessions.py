# 该文件负责提供面试会话相关 API 路由。
from fastapi import APIRouter

from app.schemas.interview import CreateSessionRequest

router = APIRouter(tags=["sessions"])


@router.post("/sessions")
def create_session(payload: CreateSessionRequest) -> dict[str, str]:
    return {
        "message": "Session endpoint scaffolded.",
        "role": payload.role,
    }


