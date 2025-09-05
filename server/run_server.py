# File: server/run_server.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
import uvicorn

# Import your routes with relative imports
from routes import ping_routes, ride_routes
from database.connection import DatabaseConnection

app = FastAPI(title="Mini-Uber API", version="1.0.0")

# Initialize database connection
db = DatabaseConnection()
db.connect()

# Include routers
app.include_router(ping_routes.router)
app.include_router(ride_routes.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Mini-Uber API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)