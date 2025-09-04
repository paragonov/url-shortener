from src.services.statistics.models import StatisticsResponseModel
from src.services.statistics.repository import StatisticsRepository


class StatisticsService:
    def __init__(self, statistics_repository: StatisticsRepository) -> None:
        self.statistics_repository = statistics_repository

    async def get_statistics_by_short_url_code(self, code: str) -> StatisticsResponseModel:
        return await self.statistics_repository.get_by_code(code=code)
