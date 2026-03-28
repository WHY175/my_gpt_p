from fastapi import Header, HTTPException, status
from src.core.security import verify_token
from src.core.redis_client import get_redis
from src.services.auth_service import get_user_groups_and_permissions

async def get_current_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    token = authorization.split(" ", 1)[1].strip()
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    redis = await get_redis()
    if not await redis.get(f"session:{token}"):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session expired")
    groups, permissions = await get_user_groups_and_permissions(payload["uid"])
    payload["groups"] = groups
    payload["permissions"] = permissions
    return payload

def require_permission(permission_code: str):
    async def checker(authorization: str | None = Header(default=None)):
        user = await get_current_user(authorization)
        if user.get("role") == "admin":
            return user
        if permission_code not in set(user.get("permissions", [])):
            raise HTTPException(status_code=403, detail=f"Missing permission: {permission_code}")
        return user
    return checker
