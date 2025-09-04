from datetime import datetime

from pydantic import BaseModel


class StatisticsResponseModel(BaseModel):
    full_url: str
    counter: int
    created_at: datetime
