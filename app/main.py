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

    try:
        load_secrets_from_key_vault(settings)
        logger.info("Loaded API credentials from Azure Key Vault")
    except Exception as e:
        logger.error("Failed to load secrets from Key Vault: %s", e)
        raise
