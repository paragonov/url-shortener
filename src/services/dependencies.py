from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.database.database import session


def get_session() -> AsyncSession:
    return session()
