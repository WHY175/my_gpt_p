from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException, status, Header
from src.core.security import create_token
from src.core.redis_client import get_redis
from src.services.auth_service import authenticate_user

router = APIRouter()

class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)

class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str = Field(min_length=6, max_length=128)

@router.post("/login")
async def login(data: LoginRequest):
    user = await authenticate_user(data.username, data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_token({"uid": user["id"], "username": user["username"], "role": user["role"]})
    redis = await get_redis()
    await redis.setex(f"session:{token}", 3600, user["username"])
    return {"access_token": token, "token_type": "bearer", "user": user, "expires_in": 3600}

@router.post("/logout")
async def logout(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=400, detail="Missing bearer token")
    token = authorization.split(" ", 1)[1].strip()
    redis = await get_redis()
    await redis.delete(f"session:{token}")
    return {"message": "logged out"}
