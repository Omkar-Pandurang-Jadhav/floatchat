from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


# -------------------------------
# Custom application error
# -------------------------------
class AppError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code


# -------------------------------
# Handle AppError
# -------------------------------
async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.message,
            "path": request.url.path
        }
    )


# -------------------------------
# Handle validation errors (FastAPI / Pydantic)
# -------------------------------
async def validation_error_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": "Invalid request parameters",
            "details": exc.errors(),
            "path": request.url.path
        }
    )


# -------------------------------
# Handle unexpected crashes
# -------------------------------
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": str(exc),
            "path": request.url.path
        }
    )
