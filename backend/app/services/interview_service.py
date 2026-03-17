# 该文件负责承载面试会话创建与题目生成相关业务逻辑。
"""Service layer for creating interview sessions and generating questions."""

from __future__ import annotations

from typing import Final
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.interview import InterviewQuestion, InterviewSession

_QUESTION_COUNT: Final[int] = 5

_QUESTION_TEMPLATES: Final[dict[str, list[tuple[str, str]]]] = {
    "project": [
        ("project", "请介绍一个你主导的项目，并说明你的核心职责。"),
        ("project", "你在项目中遇到过最难的技术问题是什么？如何解决？"),
        ("project", "如果要把该项目重构为可扩展架构，你会优先改哪里？"),
        ("project", "项目上线后你如何衡量效果，并做过哪些迭代优化？"),
        ("project", "回顾这个项目，你认为最值得复用的工程实践是什么？"),
    ],
    "behavioral": [
        ("behavioral", "讲一个你在高压下完成任务的例子，你如何分配优先级？"),
        ("behavioral", "遇到团队意见冲突时，你通常如何推动达成共识？"),
        ("behavioral", "你最近一次收到负面反馈是什么？你做了哪些改进？"),
        ("behavioral", "描述一次你主动承担超出职责范围工作的经历。"),
        ("behavioral", "如果目标突然变化，你如何调整计划并稳定团队节奏？"),
    ],
    "mixed": [
        ("project", "请介绍一个你参与度最高的项目，并说明技术选型原因。"),
        ("behavioral", "项目推进受阻时，你如何与协作方沟通并推动落地？"),
        ("project", "该项目里你做过的性能或稳定性优化有哪些？"),
        ("behavioral", "你如何处理需求不明确但交付时间固定的场景？"),
        ("project", "如果再做一次这个项目，你会优先改进哪一部分？"),
    ],
}


class SessionNotFoundError(Exception):
    """Raised when a session does not exist."""


# 这个函数负责根据 session_id 查询单个会话并在不存在时抛出业务异常。
def get_session(db: Session, session_id: str) -> InterviewSession:
    session = db.scalar(
        select(InterviewSession).where(InterviewSession.id == session_id)
    )
    if session is None:
        raise SessionNotFoundError(f"Interview session not found: {session_id}")
    return session


# 这个函数负责始终按 order_no 升序返回指定会话的题目列表。
def get_questions(db: Session, session_id: str) -> list[InterviewQuestion]:
    get_session(db, session_id)
    return list(
        db.scalars(
            select(InterviewQuestion)
            .where(InterviewQuestion.session_id == session_id)
            .order_by(InterviewQuestion.order_no.asc())
        ).all()
    )


# 这个函数负责按 interview_type 生成固定题目模板并返回稳定结构数据。
def _build_question_specs(interview_type: str) -> list[tuple[str, str]]:
    templates = _QUESTION_TEMPLATES.get(interview_type, _QUESTION_TEMPLATES["mixed"])
    return templates[:_QUESTION_COUNT]


# 这个函数负责在会话首次生成题目并在已有题目时直接返回有序结果以保证幂等。
def generate_questions(db: Session, session_id: str) -> list[InterviewQuestion]:
    session = get_session(db, session_id)

    existing_questions = get_questions(db, session_id)
    if existing_questions:
        return existing_questions

    question_specs = _build_question_specs(session.interview_type)
    new_questions = [
        InterviewQuestion(
            id=str(uuid4()),
            session_id=session.id,
            question_text=question_text,
            question_type=question_type,
            order_no=index,
        )
        for index, (question_type, question_text) in enumerate(question_specs, start=1)
    ]
    db.add_all(new_questions)
    db.commit()
    return get_questions(db, session_id)


# 这个函数负责创建会话记录并触发一次题目生成以形成完整初始数据。
def create_session(
    db: Session,
    role: str,
    job_description: str,
    resume_text: str,
    interview_type: str,
) -> InterviewSession:
    session = InterviewSession(
        id=str(uuid4()),
        role=role,
        job_description=job_description,
        resume_text=resume_text,
        interview_type=interview_type,
        status="draft",
    )
    db.add(session)
    db.commit()
    generate_questions(db, session.id)
    return get_session(db, session.id)
