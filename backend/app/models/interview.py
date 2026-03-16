# 该文件负责定义面试会话相关的数据库模型。
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    role: Mapped[str] = mapped_column(String(100))
    job_description: Mapped[str] = mapped_column(Text())
    resume_text: Mapped[str] = mapped_column(Text())
    interview_type: Mapped[str] = mapped_column(String(32))
    status: Mapped[str] = mapped_column(String(32), default="draft")


