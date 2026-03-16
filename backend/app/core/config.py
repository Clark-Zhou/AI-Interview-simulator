# 该文件负责定义后端运行配置与默认环境变量。
import os
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_DB_PATH = BASE_DIR / "data" / "app.db"


@dataclass(frozen=True)
class Settings:
    app_name: str = "AI Interview Simulator"
    database_url: str = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{DEFAULT_DB_PATH.as_posix()}",
    )
    llm_provider: str = os.getenv("LLM_PROVIDER", "siliconflow")
    llm_base_url: str = os.getenv("LLM_BASE_URL", "https://api.siliconflow.cn/v1")
    llm_model: str = os.getenv("LLM_MODEL", "Qwen/Qwen2.5-72B-Instruct")


settings = Settings()


