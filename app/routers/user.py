import logging

from fastapi import APIRouter, Depends

from app.config import get_settings
from app.dependencies import verify_api_credentials
from app.models.level import LevelData, LevelInquiryResponse
from app.models.user import UserData, UserInquiryResponse
from app.services.ms_graph import get_app_roles

logger = logging.getLogger("app.routers.user")

router = APIRouter(prefix="/user", tags=["user"])


@router.get("/levelInquiry", response_model=LevelInquiryResponse)
async def level_inquiry(credentials: dict = Depends(verify_api_credentials)):
    request_uid = credentials["requestUID"]
    logger.info("levelInquiry called", extra={"requestUID": request_uid})

    settings = get_settings()

    try:
        app_roles = await get_app_roles(settings)
    except Exception as e:
        logger.error("Failed to fetch appRoles: %s", e, extra={"requestUID": request_uid})
        return LevelInquiryResponse(
            resStatus="E",
            errorDesc=str(e),
            APP_CODE=settings.app_code,
            Levels=[],
        )

    levels = [
        LevelData(
            LEVEL=role.get("value", ""),
            DESCRIPTION=role.get("description", ""),
            FUNCTION=role.get("displayName", ""),
        )
        for role in app_roles
        if role.get("isEnabled", False)
    ]

    logger.info(
        "levelInquiry completed, levels_count=%d",
        len(levels),
        extra={"requestUID": request_uid},
    )

    return LevelInquiryResponse(
        resStatus="C",
        errorDesc="",
        APP_CODE=settings.app_code,
        Levels=levels,
    )


@router.get("/userInquiry", response_model=UserInquiryResponse)
async def user_inquiry(credentials: dict = Depends(verify_api_credentials)):
    request_uid = credentials["requestUID"]
    logger.info("userInquiry called", extra={"requestUID": request_uid})

    settings = get_settings()

    # TODO: implement actual data retrieval
    sample_users = [
        UserData(
            EMP_ID="12345",
            USER_ID="s12345",
            NAME="tester surname",
            EMAIL="test@scb.co.th",
            MGR_ID="67890",
            PHONE="021111111",
            ORG_TYPE="Branch",
            ORG_ID="",
            ORG_NAME="",
            OC_CODE="0111",
            BR_CODE="0111",
            BR_NAME="Test branch",
            JOB_CODE="",
            JOB_TITLE="Teller",
            CORP_TITLE="Branch",
            STATUS="0",
            STATUS_LOCK="1",
            DATE_CREATE="",
            DATE_LAST_LOGON="2019-01-31 10:00:00",
            TYPE_OF_ACCOUNT="",
            LEVEL="A",
            LIMIT="",
        ),
    ]

    logger.info(
        "userInquiry completed, users_count=%d",
        len(sample_users),
        extra={"requestUID": request_uid},
    )

    return UserInquiryResponse(
        resStatus="C",
        errorDesc="",
        APP_CODE=settings.app_code,
        Users=sample_users,
    )
