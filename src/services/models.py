from pydantic import BaseModel


class UrlsModel(BaseModel):
    full_url: str
    short_url: str
    code: str
    counter: int
