from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from src.infrastructure.database.database import create_tables
from src.infrastructure.errors.handlers import pydantic_validation_errors_handler


def create_app(routers, **kwargs):

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        # Startup tasks

        await create_tables()

        yield
        # Shutdown tasks

    _app = FastAPI(lifespan=lifespan, **kwargs)

    for router in routers:
        _app.include_router(router)

    _app.exception_handler(RequestValidationError)(pydantic_validation_errors_handler)

    return _app
