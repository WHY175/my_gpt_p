from datetime import datetime
from fastapi import APIRouter
router = APIRouter()

@router.get("/info")
async def info():
    return {"service": "demo", "status": "ok", "timestamp": datetime.utcnow().isoformat() + "Z"}
