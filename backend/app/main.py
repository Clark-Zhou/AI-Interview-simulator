# 该文件负责创建 FastAPI 应用并注册系统路由。
from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.sessions import router as sessions_router
from app.core.config import settings

app = FastAPI(title=settings.app_name)
app.include_router(health_router)
app.include_router(sessions_router, prefix="/api")


