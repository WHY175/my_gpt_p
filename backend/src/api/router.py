from fastapi import APIRouter
from src.api.v1 import auth, testing, admin, demo
api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(testing.router, prefix="/testing", tags=["testing"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
api_router.include_router(demo.router, prefix="/demo", tags=["demo"])
