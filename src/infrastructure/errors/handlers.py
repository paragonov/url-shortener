from fastapi import status
from fastapi.exceptions import RequestValidationError
from fastapi.requests import Request
from fastapi.responses import JSONResponse


def pydantic_validation_errors_handler(_: Request, error: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        content=[
            {
                "message": err["msg"],
                "path": list(err["loc"]),
            }
            for err in error.errors()
        ],
        status_code=status.HTTP_400_BAD_REQUEST,
    )
