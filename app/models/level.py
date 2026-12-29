from pydantic import BaseModel


class LevelData(BaseModel):
    LEVEL: str
    DESCRIPTION: str
    FUNCTION: str = ""


class LevelInquiryResponse(BaseModel):
    resStatus: str
    errorDesc: str = ""
    APP_CODE: str
    Levels: list[LevelData]
