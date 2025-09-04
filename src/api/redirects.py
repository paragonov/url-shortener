from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse

from src.services.redirects.dependencies import get_redirects_service
from src.services.redirects.service import RedirectsService

router = APIRouter(prefix="/s", tags=["Redirects"])


@router.get(
    path="/{code}",
    response_class=RedirectResponse,
    name="Redirect by code to full url",
)
async def redirect_to_full_url(
    code: str,
    redirects_service: RedirectsService = Depends(get_redirects_service),
) -> RedirectResponse:
    return await redirects_service.redirect_to_full_url(code=code)
