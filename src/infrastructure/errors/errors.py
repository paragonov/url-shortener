from fastapi import status
from fastapi.exceptions import HTTPException


class Http404Error(HTTPException):
    def __init__(self):
        status_code = status.HTTP_404_NOT_FOUND
        detail = "Not Found"

        super().__init__(status_code, detail)
