import time
from fastapi import HTTPException, Request
from src.core.config import settings
from src.core.redis_client import get_redis

async def rate_limit(request: Request):
    ip = request.client.host if request.client else "unknown"
    key = f"ratelimit:{ip}:{int(time.time() // 60)}"
    redis = await get_redis()
    count = await redis.incr(key)
    if count == 1:
        await redis.expire(key, 60)
    if count > settings.RATE_LIMIT_PER_MINUTE:
        raise HTTPException(status_code=429, detail="Too many requests")
