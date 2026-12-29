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

    if apiId != settings.api_id or apiKey != settings.api_key:
        logger.warning(
            "Authentication failed for apiId=%s",
            apiId,
            extra={"requestUID": requestUID},
        )
        raise HTTPException(
            status_code=401,
            detail={"resStatus": "E", "errorDesc": "APIKEY is incorrect."},
        )

    return {"apiId": apiId, "apiKey": apiKey, "requestUID": requestUID}
