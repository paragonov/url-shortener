from fastapi import HTTPException, status
from fastapi.responses import RedirectResponse

from src.services.redirects.repository import RedirectsRepository


class RedirectsService:
    def __init__(self, redirects_repository: RedirectsRepository) -> None:
        self.redirects_repository = redirects_repository

    async def redirect_to_full_url(self, code: str) -> RedirectResponse:
        model = await self.redirects_repository.get_by_code_and_update_counter(code=code)
        if not model:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

        return RedirectResponse(url=model.full_url)
