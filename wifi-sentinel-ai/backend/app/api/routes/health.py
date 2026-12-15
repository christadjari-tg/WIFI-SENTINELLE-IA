from fastapi import APIRouter
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from backend.app.db.session import engine

router = APIRouter(tags=["health"])

@router.get("/")
def root():
    return {"name": "WIFI SENTINEL AI", "status": "running", "docs": "/docs"}

@router.get("/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        database_status = "ok"
    except SQLAlchemyError:
        database_status = "unavailable"
    return {
        "status": "ok" if database_status == "ok" else "degraded",
        "database": database_status,
    }
