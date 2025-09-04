from pydantic import BaseModel


class RedirectsCounterMulModel(BaseModel):
    counter: int
