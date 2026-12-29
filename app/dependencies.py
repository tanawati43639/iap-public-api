import logging

from fastapi import Header, HTTPException

from app.config import get_settings

logger = logging.getLogger("app.auth")


async def verify_api_credentials(
    apiId: str = Header(..., description="Api Id"),
    apiKey: str = Header(..., description="Api Key"),
    requestUID: str = Header(..., description="Request ID of transaction"),
) -> dict:
    settings = get_settings()

    if apiId != settings.api_id:
        logger.warning("Authentication failed: invalid apiId=%s", apiId, extra={"requestUID": requestUID})
        raise HTTPException(
            status_code=401,
            detail={"resStatus": "E", "errorDesc": "apiId is incorrect."},
        )

    if apiKey != settings.api_key:
        logger.warning("Authentication failed: invalid apiKey for apiId=%s", apiId, extra={"requestUID": requestUID})
        raise HTTPException(
            status_code=401,
            detail={"resStatus": "E", "errorDesc": "apiKey is incorrect."},
        )

    return {"apiId": apiId, "apiKey": apiKey, "requestUID": requestUID}
