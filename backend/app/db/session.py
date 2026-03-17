# 该文件负责初始化数据库引擎与会话工厂。
from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings


def _ensure_sqlite_writable(database_url: str) -> None:
    url = make_url(database_url)
    if url.get_backend_name() != "sqlite":
        return

    database = url.database
    if not database or database == ":memory:":
        return

    db_path = Path(database).expanduser().resolve()

    try:
        db_path.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise RuntimeError(
            f"SQLite database directory is not writable: '{db_path.parent}'."
        ) from exc

    if db_path.exists() and db_path.is_dir():
        raise RuntimeError(
            f"SQLite database path points to a directory, expected a file: '{db_path}'."
        )

    existed_before = db_path.exists()
    try:
        with db_path.open("a+b"):
            pass
    except OSError as exc:
        raise RuntimeError(
            f"SQLite database file is not writable: '{db_path}'."
        ) from exc
    finally:
        if not existed_before and db_path.exists():
            db_path.unlink(missing_ok=True)


_ensure_sqlite_writable(settings.database_url)

engine = create_engine(
    settings.database_url,
    future=True,
    connect_args={"check_same_thread": False}
    if settings.database_url.startswith("sqlite")
    else {},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
