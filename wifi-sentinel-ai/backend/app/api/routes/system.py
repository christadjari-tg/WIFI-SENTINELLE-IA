import platform
import sys
from fastapi import APIRouter
from backend.app.core.config import get_settings

router = APIRouter(prefix="/system", tags=["system"])

@router.get("/info")
def system_info():
    settings = get_settings()
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
        "platform": platform.system(),
        "platform_release": platform.release(),
        "python": sys.version.split()[0],
    }
