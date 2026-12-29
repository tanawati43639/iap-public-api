import logging

from fastapi import APIRouter, Depends

from app.dependencies import verify_api_credentials
from app.models.level import LevelData, LevelInquiryResponse
from app.models.user import UserData, UserInquiryResponse

logger = logging.getLogger("app.routers.user")

router = APIRouter(prefix="/user", tags=["user"])


@router.get("/levelInquiry", response_model=LevelInquiryResponse)
async def level_inquiry(credentials: dict = Depends(verify_api_credentials)):
    request_uid = credentials["requestUID"]
    logger.info("levelInquiry called", extra={"requestUID": request_uid})

    # TODO: implement actual data retrieval
    sample_levels = [
        LevelData(LEVEL="A", DESCRIPTION="A level", FUNCTION="A01"),
        LevelData(LEVEL="A", DESCRIPTION="A level", FUNCTION="A02"),
        LevelData(LEVEL="B", DESCRIPTION="B level", FUNCTION=""),
        LevelData(LEVEL="C", DESCRIPTION="C level", FUNCTION=""),
    ]

    logger.info(
        "levelInquiry completed, levels_count=%d",
        len(sample_levels),
        extra={"requestUID": request_uid},
    )

    return LevelInquiryResponse(
        resStatus="C",
        errorDesc="",
        APP_CODE="ABC",
        Levels=sample_levels,
    )


@router.get("/userInquiry", response_model=UserInquiryResponse)
async def user_inquiry(credentials: dict = Depends(verify_api_credentials)):
    request_uid = credentials["requestUID"]
    logger.info("userInquiry called", extra={"requestUID": request_uid})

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
        APP_CODE="ABC",
        Users=sample_users,
    )
