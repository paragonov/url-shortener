from src.infrastructure.database.repository import BaseRepository
from src.infrastructure.database.tables import Urls
from src.services.models import UrlsModel
from src.services.shortener.models import ShortenerResponseModel


class UrlsRepository(BaseRepository):
    model = Urls

    async def get_by_code(self, code: str) -> UrlsModel:
        _object = await self._get(key="code", value=code)
        return UrlsModel.model_validate(_object, from_attributes=True)

    async def create(self, model: UrlsModel) -> ShortenerResponseModel:
        _object = await self._create(model.model_dump())
        return ShortenerResponseModel.model_validate(_object, from_attributes=True)

    async def update(self, code: str, model: UrlsModel) -> None:
        await self._update(key="code", value=code, payload=model.model_dump(exclude_unset=True))
