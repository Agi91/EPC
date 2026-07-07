from fastapi import APIRouter
from pydantic import BaseModel, Field
from ai.config.settings import settings

router = APIRouter()

class HealthResponse(BaseModel):
    """Pydantic model representing the response for the health check endpoint."""
    status: str = Field(
        ...,
        description="The status of the service (e.g., 'ok')"
    )
    environment: str = Field(
        ...,
        description="The environment the application is currently running in"
    )

class VersionResponse(BaseModel):
    """Pydantic model representing the response for the version endpoint."""
    version: str = Field(
        ...,
        description="The semantic version number of the AI platform"
    )
    name: str = Field(
        ...,
        description="The name of the application"
    )

@router.get(
    "/health",
    response_model=HealthResponse,
    tags=["System"],
    summary="Health Check",
    description="Simple health check endpoint to verify the service is running."
)
async def health_check() -> HealthResponse:
    """Returns the health status of the application.

    Returns:
        HealthResponse: Object containing system status and runtime environment.
    """
    return HealthResponse(status="ok", environment=settings.APP_ENV)

@router.get(
    "/version",
    response_model=VersionResponse,
    tags=["System"],
    summary="Get Service Version",
    description="Endpoint to query the service metadata and semantic version."
)
async def get_version() -> VersionResponse:
    """Returns the current application name and version.

    Returns:
        VersionResponse: Object containing name and version metadata.
    """
    return VersionResponse(version=settings.VERSION, name=settings.APP_NAME)
