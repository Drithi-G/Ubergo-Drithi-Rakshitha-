from fastapi import APIRouter, HTTPException
from models.ping_model import PingRequest, PingResponse

router = APIRouter()

@router.post("/ping", response_model=PingResponse)
async def ping_pong(request: PingRequest):
    # BUG: Missing validation check - should verify request.data == "ping"
    # This will respond with "pong" for ANY data value
    if request.data:
        return PingResponse(message="pong", status="success")
    else:
        raise HTTPException(status_code=400, detail="Invalid request")