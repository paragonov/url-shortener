from fastapi import Depends

from src.services.dependencies import get_session
from src.services.statistics.repository import StatisticsRepository
from src.services.statistics.service import StatisticsService


def get_statistics_repository() -> StatisticsRepository:
    return StatisticsRepository(session=get_session())

def get_statistics_service(statistics_repository: StatisticsRepository = Depends(get_statistics_repository)) -> StatisticsService:
    return StatisticsService(
        statistics_repository=statistics_repository,
    )
