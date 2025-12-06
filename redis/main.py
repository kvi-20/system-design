
import redis

client = redis.Redis(host='localhost', port=6379, db=0,decode_responses=True)

def is_allowed(client_ip: str, limit: int = 5, window: int = 60) -> bool:
    import time
    current_window = int(time.time()) // window
    key = f"rate_limiter:{client_ip}:{current_window}"

    count = client.incr(key)
    if count == 1:
        client.expire(key, window)
    return count <= limit

from fastapi import FastAPI, Request

app=FastAPI()

@app.get("/api")
async def rate_limiter(request: Request):
    client_ip = request.client.host
    if not is_allowed(client_ip):
        return {"error": "Too many requests"}
    return {"message": "Request successful"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)