from pydantic import BaseModel


class CreateSessionRequest(BaseModel):
    role: str
    job_description: str
    resume_text: str
    interview_type: str

