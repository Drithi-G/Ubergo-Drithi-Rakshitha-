from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Mini-Uber!"}

@app.post("/api/v1/ping")
def ping_pong(data: dict):
    return {"message": "pong", "status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)