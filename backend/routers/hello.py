from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime, timezone
from typing import Optional
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api", tags=["hello"])

class HelloRequest(BaseModel):
    name: Optional[str] = None
    timestamp: Optional[datetime] = None

@router.get("/hello")
async def get_hello():
    """Simple hello endpoint for testing"""
    return {"message": "Hello from DeepTutor API!", "status": "success"}

@router.post("/hello")
async def post_hello(request: HelloRequest):
    """Post hello with optional name parameter"""
    name = request.name
    if not name or not name.strip():
        return JSONResponse(
            status_code=400,
            content={"message": "Hello,!", "detail": "Name cannot be empty", "status": "error"}
        )
    timestamp = request.timestamp or datetime.now(timezone.utc)
    
    return {
        "message": f"Hello, {name}!",
        "timestamp": timestamp.isoformat(),
        "status": "success"
    }

@router.get("/greet/{name}")
async def greet_name(name: str):
    """Personalized greeting endpoint"""
    if not name.strip():
        return JSONResponse(
            status_code=400,
            content={"message": "Hello,!", "detail": "Name cannot be empty", "status": "error"}
        )
    
    return {
        "message": f"Hello, {name}!",
        "length": len(name),
        "status": "success"
    }

@router.get("/status")
async def get_status():
    """System status endpoint"""
    return {
        "status": "ok",
        "service": "DeepTutor API",
        "version": "0.1.0",
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    }
