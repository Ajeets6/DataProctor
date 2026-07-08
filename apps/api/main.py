from fastapi import FastAPI

from packages.common.settings import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create the API application."""
    app_settings = settings or Settings()
    app = FastAPI(
        title=app_settings.service_name,
        version=app_settings.service_version,
    )

    @app.get("/health", tags=["system"])
    async def health_check() -> dict[str, str]:
        return {"status": "ok", "service": app_settings.service_name}

    return app


app = create_app()
