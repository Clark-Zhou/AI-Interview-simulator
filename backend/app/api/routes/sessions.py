# 该文件负责提供面试会话相关 API 路由。
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.interview import CreateSessionRequest

router = APIRouter(tags=["sessions"])


@router.post("/sessions")
def create_session(
    payload: CreateSessionRequest,
    db: Session = Depends(get_db),
) -> dict[str, str]:
    _ = db
    return {
        "message": "Session endpoint scaffolded.",
        "role": payload.role,
    }
