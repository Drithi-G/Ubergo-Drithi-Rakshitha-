from pydantic import BaseModel
from typing import Optional

class RideRequest(BaseModel):
    source_location: str
    dest_location: str
    user_id: str

class RideResponse(BaseModel):
    message: str
    ride_id: str
    source_location: str
    dest_location: str
    user_id: str
    status: Optional[str] = "pending"