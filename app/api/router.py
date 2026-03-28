from fastapi import APIRouter
from app.api import auth,pages,demo
api_router=APIRouter()
api_router.include_router(auth.router,prefix='/auth')
api_router.include_router(pages.router,prefix='/pages')
api_router.include_router(demo.router,prefix='/demo')
