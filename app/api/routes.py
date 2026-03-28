from fastapi import APIRouter
from app.api import auth, pages

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(pages.router, prefix="/pages", tags=["pages"])
