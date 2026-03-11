from app.core.config import settings


class LLMClient:
    def __init__(self) -> None:
        self.provider = settings.llm_provider
        self.base_url = settings.llm_base_url
        self.model = settings.llm_model

