from datetime import datetime
from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/info")
async def info():
    return {"service": "demo", "status": "ok", "timestamp": datetime.utcnow().isoformat() + "Z"}

@router.get("/slow")
async def slow():
    import asyncio
    await asyncio.sleep(1.2)
    return {"service": "demo", "status": "slow", "timestamp": datetime.utcnow().isoformat() + "Z"}

@router.get("/error")
async def error():
    raise HTTPException(status_code=500, detail="demo internal error")
