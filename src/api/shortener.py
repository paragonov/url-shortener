from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from src.config.settings import settings
from src.services.shortener.dependencies import get_shortener_service
from src.services.shortener.models import ShortenerRequestModel, ShortenerResponseModel
from src.services.shortener.service import ShortenerService

router = APIRouter(prefix=settings.API_PREFIX + "/shorten", tags=["Shortener"])


@router.post(
    path="/{code}",
    response_class=JSONResponse,
    name="Create short url",
)
async def create_short_url(
    body: ShortenerRequestModel,
    shortener_service: ShortenerService = Depends(get_shortener_service),
) -> ShortenerResponseModel:
    return await shortener_service.create_short_url(model=body)
