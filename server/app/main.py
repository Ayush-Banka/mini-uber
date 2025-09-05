from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class PingRequest(BaseModel):
    data: str

@app.post("/ping")
async def ping(request: PingRequest):
    if request.data == "ping":
        # Bug: This will cause a delay before responding
        import time
        time.sleep(5)  # Artificial delay of 5 seconds
        return {"response": "pong"}
    raise HTTPException(status_code=400, detail="Invalid request data")
