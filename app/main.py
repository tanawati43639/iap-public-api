import logging

from fastapi import FastAPI

from app.config import get_settings, load_secrets_from_key_vault
from app.logging_config import setup_logging
from app.middleware import RequestLoggingMiddleware
from app.routers import health, user

setup_logging()
logger = logging.getLogger("app.main")

app = FastAPI(title="IAP Public API", version="1.0.0")

app.add_middleware(RequestLoggingMiddleware)

app.include_router(health.router)
app.include_router(user.router)


@app.on_event("startup")
async def startup_event():
    settings = get_settings()

    if settings.api_id and settings.api_key:
        logger.info("Using credentials from environment variables")
        return

    try:
        load_secrets_from_key_vault(settings)
        logger.info("Loaded secrets from Azure Key Vault")
    except Exception as e:
        logger.warning("Failed to load secrets from Key Vault: %s", e)
        logger.warning("Set IAP_API_ID and IAP_API_KEY environment variables for local development")
