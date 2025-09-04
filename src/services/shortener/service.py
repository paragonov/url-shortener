import secrets
import string

from src.config.settings import settings
from src.services.models import UrlsModel
from src.services.shortener.models import ShortenerRequestModel, ShortenerResponseModel
from src.services.shortener.repository import ShortenerRepository


class ShortenerService:
    def __init__(self, shortener_repository: ShortenerRepository) -> None:
        self.shortener_repository = shortener_repository

    @classmethod
    def _generate_short_code(cls, length: int = settings.SHORT_CODE_LENGTH) -> str:
        alphabet = string.ascii_letters + string.digits
        return "".join(secrets.choice(alphabet) for _ in range(length))

    async def create_short_url(self, model: ShortenerRequestModel) -> ShortenerResponseModel:
        code = self._generate_short_code()
        urls_model = UrlsModel(
            full_url=str(model.url),
            short_url=settings.SHORT_URL_PREFIX.format(code=code),
            code=code,
            counter=0,
        )

        return await self.shortener_repository.create(urls_model)
