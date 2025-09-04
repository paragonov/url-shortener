import validators
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, HttpUrl, field_validator

from src.config.settings import settings


class ShortenerRequestModel(BaseModel):
    url: HttpUrl

    @field_validator("url")
    def validate_url(cls, url: HttpUrl) -> HttpUrl:
        if not validators.url(str(url)) :
            raise RequestValidationError(errors=[{"msg": "Invalid URL", "loc": ["body", "url"]}])

        return url


class ShortenerResponseModel(BaseModel):
    short_url: str
    code: str


    @field_validator("short_url")
    def validate_short_url(cls, short_url: str) -> str:
        return settings.SERVICE_HOST + short_url