from fastapi import Request, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.auth_jwt import decode_token_from_header
from app.services.auth_service import AuthService
from app.core.auth_db import get_auth_db
from typing import Optional


class AuthMiddleware(BaseHTTPMiddleware):
    """Authentication middleware for protecting routes."""
    
    async def dispatch(self, request: Request, call_next):
        """Process request and add authentication context."""
        
        if request.method == "OPTIONS":
            return await call_next(request)
        
        path = request.url.path
        
        public_paths = [
            "/",
            "/health",
            "/redoc",
            "/api/auth/signup",
            "/api/auth/login", 
            "/api/auth/refresh",
            
        ]
        
        if any(path.startswith(public_path) for public_path in public_paths):
            return await call_next(request)
        
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization header required",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Decode token
        token_data = decode_token_from_header(auth_header)
        if not token_data:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Check token type
        if token_data.get("type") != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        request.state.user_id = token_data.get("sub")
        request.state.user_email = token_data.get("email")
        request.state.user_username = token_data.get("username")
        request.state.user_role = int(token_data.get("role"))
        
        return await call_next(request)


async def get_current_user(request: Request):
    """Get current authenticated user from request state."""
    if not hasattr(request.state, "user_id"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authenticated"
        )
    
    async for db in get_auth_db():
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(request.state.user_id)
        return user


# Dependency to check admin role
async def require_admin(request: Request):
    """Require admin role for endpoint access."""
    if not hasattr(request.state, "user_role"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authenticated"
        )
    
    user_role = request.state.user_role
    if user_role > 10:  # admin = 10
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    
    return True


async def require_user_or_higher(request: Request):
    """Require user role or higher for endpoint access."""
    if not hasattr(request.state, "user_role"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authenticated"
        )
    
    user_role = request.state.user_role
    if user_role > 20:  # user = 20
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User access required"
        )
    
    return True
