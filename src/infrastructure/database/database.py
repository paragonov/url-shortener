from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    async_sessionmaker,
    create_async_engine,
)

from src.config.settings import settings
from src.infrastructure.database.tables import Urls

engine: AsyncEngine = create_async_engine(
    str(settings.database_dsn), future=True, pool_pre_ping=True, echo=False,
)
session: async_sessionmaker = async_sessionmaker(
    engine, expire_on_commit=False, autoflush=False,
)

async def create_tables():
    async with engine.begin() as conn:
       await conn.run_sync(Urls.metadata.create_all)
