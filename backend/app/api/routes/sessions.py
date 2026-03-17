# 该文件负责提供面试会话相关 API 路由。
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.interview import (
    CreateSessionRequest,
    CreateSessionResponse,
    QuestionResponse,
    SessionResponse,
)
from app.services.interview_service import (
    SessionNotFoundError,
    create_session as create_session_service,
    get_questions as get_questions_service,
    get_session as get_session_service,
)

router = APIRouter(tags=["sessions"])


def _raise_not_found(exc: SessionNotFoundError) -> None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("/sessions", response_model=CreateSessionResponse)
def create_session(
    payload: CreateSessionRequest,
    db: Session = Depends(get_db),
) -> CreateSessionResponse:
    created = create_session_service(
        db,
        role=payload.role,
        job_description=payload.job_description,
        resume_text=payload.resume_text,
        interview_type=payload.interview_type,
    )
    return CreateSessionResponse(session_id=created.id)


@router.get("/sessions/{session_id}", response_model=SessionResponse)
def get_session(session_id: str, db: Session = Depends(get_db)) -> SessionResponse:
    try:
        session = get_session_service(db, session_id)
    except SessionNotFoundError as exc:
        _raise_not_found(exc)
    return SessionResponse.model_validate(session)


@router.get("/sessions/{session_id}/questions", response_model=list[QuestionResponse])
def get_questions(
    session_id: str,
    db: Session = Depends(get_db),
) -> list[QuestionResponse]:
    try:
        questions = get_questions_service(db, session_id)
    except SessionNotFoundError as exc:
        _raise_not_found(exc)
    return [QuestionResponse.model_validate(item) for item in questions]
