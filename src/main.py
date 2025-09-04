from fastapi import FastAPI

from src.api.redirects import router as redirects_router
from src.api.shortener import router as shortener_router
from src.api.statistics import router as statistics_router
from src.config.settings import settings
from src.infrastructure.application.factory import create_app

app: FastAPI = create_app(
    routers=(redirects_router, shortener_router, statistics_router),
    debug=settings.debug,
)
