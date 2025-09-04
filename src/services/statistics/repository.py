from src.services.repository import UrlsRepository
from src.services.statistics.models import StatisticsResponseModel


class StatisticsRepository(UrlsRepository):

    async def get_by_code(self, code: str) -> StatisticsResponseModel:
        _object = await self._get(key="code", value=code)
        return StatisticsResponseModel.model_validate(_object, from_attributes=True)
