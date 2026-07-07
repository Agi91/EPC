import sys
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from loguru import logger

from ai.config.settings import settings
from ai.utils.logging import setup_logging
from ai.api.routes import router as system_router

# Initialize centralized logging config
setup_logging()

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
    yield
    logger.info("Application shutdown initiated. Cleaning up resources...")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Enterprise-grade AI Project Intelligence Platform for Data Centre EPC Project Delivery.",
    lifespan=lifespan
)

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
