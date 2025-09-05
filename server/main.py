from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to Mini Uber API", "status": "running"}

@app.get("/ping")
def ping():
    print("We will store this data in Postgres now")
    return {"message": "Server is running!"}

@app.post("/rides")
def create_ride(ride_data: dict):
    print("We will store this data in Postgres now")
    print(f"Ride data: {ride_data}")
    return {"status": "success", "message": "Ride created", "ride_id": 1}

@app.get("/rides")
def get_rides():
    print("We will store this data in Postgres now")
    return {"total_rides": 0, "rides": []}

if __name__ == "__main__":
    print("Starting Mini Uber Server...")
    uvicorn.run(app, host="0.0.0.0", port=8000)