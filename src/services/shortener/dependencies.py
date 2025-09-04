from fastapi import Depends

from src.services.dependencies import get_session
from src.services.shortener.repository import ShortenerRepository
from src.services.shortener.service import ShortenerService


def get_shortener_repository() -> ShortenerRepository:
    return ShortenerRepository(session=get_session())

def get_shortener_service(shortener_repository: ShortenerRepository = Depends(get_shortener_repository)) -> ShortenerService:
    return ShortenerService(
        shortener_repository=shortener_repository,
    )
