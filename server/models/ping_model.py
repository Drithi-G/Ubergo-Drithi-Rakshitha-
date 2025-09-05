from pydantic import BaseModel

class PingRequest(BaseModel):
    data: str

class PingResponse(BaseModel):
    message: str