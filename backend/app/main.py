# 该文件负责创建 FastAPI 应用并注册系统路由。
from contextlib import asynccontextmanager

from fastapi import FastAPI

import app.models  # noqa: F401
from app.api.routes.health import router as health_router
from app.api.routes.sessions import router as sessions_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine

# 启动时自动初始化数据库表
def create_db_and_tables() -> None:
    Base.metadata.create_all(bind=engine)


# FastAPI的生命周期钩子，用于在启动前/关闭后执行逻辑
@asynccontextmanager
async def lifespan(_: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(health_router)
app.include_router(sessions_router, prefix="/api")
