from redis.asyncio import Redis
from src.core.config import settings
_redis = None
async def init_redis():
    global _redis
    if _redis is None:
        _redis = Redis.from_url(settings.REDIS_URL, decode_responses=True)
async def get_redis():
    if _redis is None:
        await init_redis()
    return _redis
async def close_redis():
    global _redis
    if _redis is not None:
        await _redis.aclose()
        _redis = None
