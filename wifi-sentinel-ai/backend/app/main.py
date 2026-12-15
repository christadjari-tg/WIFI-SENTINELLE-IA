from contextlib import asynccontextmanager
from fastapi import FastAPI
from backend.app.api.routes.health import router as health_router
from backend.app.api.routes.system import router as system_router
from backend.app.core.config import get_settings
from backend.app.core.logging import configure_logging

@asynccontextmanager
async def lifespan(_: FastAPI):
    settings = get_settings()
    configure_logging(settings.log_level)
    yield

def create_app() -> FastAPI:
    settings = get_settings()
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="API locale de WIFI SENTINEL AI — fondations de la plateforme.",
        lifespan=lifespan,
    )
    application.include_router(health_router)
    application.include_router(system_router, prefix="/api/v1")
    return application

app = create_app()
