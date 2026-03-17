# 该文件负责定义面试会话接口的请求与响应数据结构。
from pydantic import BaseModel, ConfigDict


class CreateSessionRequest(BaseModel):
    role: str
    job_description: str
    resume_text: str
    interview_type: str


class CreateSessionResponse(BaseModel):
    session_id: str


class SessionResponse(BaseModel):
    id: str
    role: str
    job_description: str
    resume_text: str
    interview_type: str
    status: str

    model_config = ConfigDict(from_attributes=True)


class QuestionResponse(BaseModel):
    id: str
    session_id: str
    question_text: str
    question_type: str
    order_no: int

    model_config = ConfigDict(from_attributes=True)
