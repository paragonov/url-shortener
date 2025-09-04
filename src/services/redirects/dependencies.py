from fastapi import Depends

from src.services.dependencies import get_session
from src.services.redirects.repository import RedirectsRepository
from src.services.redirects.service import RedirectsService


def get_redirects_repository() -> RedirectsRepository:
    return RedirectsRepository(session=get_session())

def get_redirects_service(redirects_repository: RedirectsRepository = Depends(get_redirects_repository)) -> RedirectsService:
    return RedirectsService(
        redirects_repository=redirects_repository,
    )
