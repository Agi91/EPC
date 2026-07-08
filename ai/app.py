import sys
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from loguru import logger

from ai.config.settings import settings
from ai.utils.logging import setup_logging
from ai.api import router as system_router

# Initialize centralized logging config
setup_logging()

import time
from fastapi import Request

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager for the FastAPI application.

    Executes startup logic before receiving requests and shutdown cleanup on exit.
    """
    logger.info(
        "Initializing application startup. "
        "App: '{}' | Version: {} | Environment: {}",
        settings.APP_NAME,
        settings.VERSION,
        settings.APP_ENV
    )
    
    # Mandatory Configuration Validation at Startup
    logger.info("Validating mandatory environment configurations...")
    if not settings.GROQ_API_KEY or settings.GROQ_API_KEY.strip() in ["", "your_groq_api_key_here"]:
        logger.error("Configuration Error: Mandatory GROQ_API_KEY is missing or invalid.")
        raise ValueError("Missing or placeholder GROQ_API_KEY configuration variable. Startup aborted.")

    if not settings.QDRANT_URL or settings.QDRANT_URL.strip() == "":
        logger.error("Configuration Error: Mandatory QDRANT_URL is missing.")
        raise ValueError("Missing QDRANT_URL configuration variable. Startup aborted.")

    logger.info("Configuration validation completed successfully.")
    yield
    logger.info("Application shutdown initiated. Cleaning up resources...")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Enterprise-grade AI Project Intelligence Platform for Data Centre EPC Project Delivery.",
    lifespan=lifespan
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Middleware logging HTTP request timing metrics and route errors."""
    start_time = time.time()
    try:
        response = await call_next(request)
        duration = time.time() - start_time
        logger.info(
            "Request: {} {} | Status: {} | Duration: {:.4f}s",
            request.method,
            request.url.path,
            response.status_code,
            duration
        )
        return response
    except Exception as e:
        duration = time.time() - start_time
        logger.error(
            "Request Failed: {} {} | Error: {} | Duration: {:.4f}s",
            request.method,
            request.url.path,
            str(e),
            duration
        )
        raise e

# Include core system router under prefix v1
app.include_router(system_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn

    # Add directory to sys.path to ensure module imports resolve correctly when run directly
    current_path = Path(__file__).resolve().parent
    sys.path.insert(0, str(current_path))

    logger.info("Starting development server...")
    uvicorn.run(
        "app:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=(settings.APP_ENV == "development")
    )
