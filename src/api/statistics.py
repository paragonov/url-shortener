from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from src.config.settings import settings
from src.services.statistics.dependencies import get_statistics_service
from src.services.statistics.models import StatisticsResponseModel
from src.services.statistics.service import StatisticsService

router = APIRouter(prefix=settings.API_PREFIX + "/stats", tags=["Statistics"])


@router.get(
    path="/{code}",
    response_class=JSONResponse,
    name="Get statistics by short url code",
)
async def get_statistics_by_short_url_code(
    code: str,
    statistics_service: StatisticsService = Depends(get_statistics_service),
) -> StatisticsResponseModel:
    return await statistics_service.get_statistics_by_short_url_code(code=code)
