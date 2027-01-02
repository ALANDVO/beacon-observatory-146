from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import JSONResponse
import json

router = APIRouter(prefix="/api", tags=["auth"])

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str
    email: Optional[str] = None

class UserResponse(BaseModel):
    username: str
    email: Optional[str] = None
    authenticated: bool = True

# In-memory user store for demo purposes
_users = {}

@router.post("/login")
async def login(request: LoginRequest):
    """Authenticate user and return session token"""
    username = request.username
    password = request.password
    
    # Simple hardcoded check for demo; in production use proper auth
    if username == "admin" and password == "admin123":
        return {
            "status": "success",
            "message": "Login successful",
            "user": {"username": username, "authenticated": True}
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

@router.post("/register")
async def register(request: RegisterRequest):
    """Register a new user account"""
    username = request.username
    password = request.password
    email = request.email
    
    if not username or not password:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "message": "Username and password required", "detail": "Missing fields"}
        )
    
    if username in _users:
        return JSONResponse(
            status_code=409,
            content={"status": "error", "message": "Username already exists", "detail": "Conflict"}
        )
    
    _users[username] = {"password": password, "email": email}
    
    return {
        "status": "success",
        "message": "User registered successfully",
        "user": {"username": username, "email": email, "authenticated": True}
    }

@router.get("/me")
async def get_current_user():
    """Get current authenticated user info"""
    # In a real app, this would check auth tokens/session
    return {
        "status": "success",
        "message": "Auth check passed",
        "user": {"username": "admin", "authenticated": True}
    }
