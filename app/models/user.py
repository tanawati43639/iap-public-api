from pydantic import BaseModel


class UserData(BaseModel):
    EMP_ID: str
    USER_ID: str
    NAME: str
    EMAIL: str
    MGR_ID: str
    PHONE: str
    ORG_TYPE: str
    ORG_ID: str
    ORG_NAME: str
    OC_CODE: str
    BR_CODE: str
    BR_NAME: str
    JOB_CODE: str
    JOB_TITLE: str
    CORP_TITLE: str
    STATUS: str
    STATUS_LOCK: str
    DATE_CREATE: str
    DATE_LAST_LOGON: str
    TYPE_OF_ACCOUNT: str
    LEVEL: str
    LIMIT: str


class UserInquiryResponse(BaseModel):
    resStatus: str
    errorDesc: str = ""
    APP_CODE: str
    Users: list[UserData]
