import logging

import httpx

from app.config import Settings

logger = logging.getLogger("app.services.ms_graph")


async def get_access_token(settings: Settings) -> str:
    token_url = (
        f"https://login.microsoftonline.com/{settings.azure_tenant_id}/oauth2/v2.0/token"
    )
    data = {
        "grant_type": "client_credentials",
        "client_id": settings.azure_client_id,
        "client_secret": settings.azure_client_secret,
        "scope": "https://graph.microsoft.com/.default",
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            token_url,
            data=data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        response.raise_for_status()
        token = response.json()["access_token"]
        logger.info("Acquired MS Graph access token")
        return token


async def get_app_roles(settings: Settings) -> list[dict]:
    token = await get_access_token(settings)

    graph_url = (
        f"https://graph.microsoft.com/v1.0/applications/{settings.graph_app_object_id}"
        "?$select=displayName,appRoles"
    )

    async with httpx.AsyncClient() as client:
        response = await client.get(
            graph_url,
            headers={"Authorization": f"Bearer {token}"},
        )
        response.raise_for_status()
        data = response.json()

    app_name = data.get("displayName", "")
    app_roles = data.get("appRoles", [])
    logger.info("Fetched %d appRoles from %s", len(app_roles), app_name)

    return app_roles
