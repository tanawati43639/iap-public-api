from pydantic import BaseModel


class ErrorResponse(BaseModel):
    resStatus: str = "E"
    errorDesc: str
