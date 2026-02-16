from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from backend.api.scientific import router as scientific_router
from backend.api.map import router as map_router
from backend.api.chat import router as chat_router
from backend.api.comparison import router as comparison_router



from backend.utils.error_handlers import (
    AppError,
    app_error_handler,
    validation_error_handler,
    generic_exception_handler
)

app = FastAPI(title="FloatChat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "FloatChat API is running",
        "docs": "/docs"
    }

# Routers
app.include_router(comparison_router)
app.include_router(scientific_router)
app.include_router(map_router)
app.include_router(chat_router)

# Global error handlers
app.add_exception_handler(AppError, app_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)
app.add_exception_handler(Exception, generic_exception_handler)
