from datetime import UTC, datetime
from typing import TypeVar

from sqlalchemy import Column, Integer
from sqlalchemy.orm import Mapped, declarative_base, mapped_column


class _Base:
    id = Column(Integer, primary_key=True)


Base = declarative_base(cls=_Base)
Model = TypeVar("Model", bound=Base)


class Urls(Base):
    __tablename__ = "urls"

    full_url: Mapped[str] = mapped_column(nullable=False)
    short_url: Mapped[str] = mapped_column(nullable=False)
    code: Mapped[str] = mapped_column(nullable=False)
    counter: Mapped[int] = mapped_column(nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(nullable=False, default=datetime.now(UTC))

    def __str__(self):
        return f"{self.full_url}"
