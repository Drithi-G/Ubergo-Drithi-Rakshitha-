# File: server/routes/ride_routes.py
from fastapi import APIRouter
from models.ride_model import RideRequest, RideResponse
from database.connection import DatabaseConnection
import uuid

router = APIRouter()

# Initialize database connection
db = DatabaseConnection()

@router.post("/book-ride", response_model=RideResponse)
async def book_ride_endpoint(request: RideRequest):
    print("Received ride booking request:")
    print(f"Source: {request.source_location}")
    print(f"Destination: {request.dest_location}")
    print(f"User ID: {request.user_id}")
    
    # Try to store in database
    ride_data = request.dict()
    db.store_ride_data(ride_data)
    
    # Generate unique ride ID
    ride_id = str(uuid.uuid4())
    
    return RideResponse(
        message="Ride booked successfully",
        ride_id=ride_id,
        source_location=request.source_location,
        dest_location=request.dest_location,
        user_id=request.user_id
    )