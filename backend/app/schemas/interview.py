# 该文件负责定义面试会话接口的请求与响应数据结构。
from pydantic import BaseModel


class CreateSessionRequest(BaseModel):
    role: str
    job_description: str
    resume_text: str
    interview_type: str


