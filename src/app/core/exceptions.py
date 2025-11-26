from typing import Any, Dict
from fastapi import Request, status
from fastapi.responses import JSONResponse
from structlog import get_logger

logger = get_logger()

class AppError(Exception):
    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        payload: Dict[str, Any] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.payload = payload
        super().__init__(self.message)

async def app_exception_handler(request: Request, exc: AppError) -> JSONResponse:
    await logger.error(
        "application_error",
        url=str(request.url),
        error=exc.message,
        payload=exc.payload,
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message, "payload": exc.payload},
    )

async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    await logger.exception(
        "unhandled_exception",
        url=str(request.url),
        error=str(exc),
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal Server Error"},
    )
