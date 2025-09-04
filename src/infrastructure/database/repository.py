from typing import Any, Type

from sqlalchemy import Result, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.database.tables import Model
from src.infrastructure.errors.errors import Http404Error


class BaseRepository:  # type: ignore
    model: Type[Model]

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

        super().__init__()

    async def _get(self, key: str, value: Any) -> Model:
        query = select(self.model).where(
            getattr(self.model, key) == value,
        )
        result: Result = await self.session.execute(query)

        if not (model := result.unique().scalars().one_or_none()):
            raise Http404Error

        return model

    async def _create(self, payload: dict[str, Any]) -> Model:
        schema = self.model(**payload)
        self.session.add(schema)
        await self.session.flush()
        await self.session.commit()
        return schema

    async def _update(self, key: str, value: Any, payload: dict[str, Any]) -> None:
        query = (
            update(self.model)
            .where(getattr(self.model, key) == value)
            .values(payload)
            .returning(self.model)
        )
        await self.session.execute(query)
        await self.session.flush()
        await self.session.commit()
