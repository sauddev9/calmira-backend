from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.core.auth_security import verify_password
from app.core.auth_jwt import create_access_token, create_refresh_token
from app.models.auth_user import User
from app.services.auth_user_service import UserService
from typing import Union


class AuthService:
    """Service for authentication operations."""
    
    def __init__(self, db: AsyncSession):
        self.user_service = UserService(db)
        self.db = db

    async def authenticate_user(self, email: str, password: str) -> User:
        """Authenticate user with email and password."""
        try:
            user = await self.user_service.get_user_by_email(email)
            
            if not verify_password(password, user.password_hash):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid credentials"
                )
            
            return user
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials"
            )

    async def login_user(self, email: str, password: str) -> dict:
        """Login user and return tokens."""
        user = await self.authenticate_user(email, password)
        
        claims = {
            "sub": str(user.id),
            "email": user.email,
            "username": user.username,
            "role": user.role
        }
        
        access_token = create_access_token(claims)
        refresh_token = create_refresh_token(claims)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role
            }
        }

    async def refresh_user_tokens(self, refresh_token: str) -> dict:
        """Refresh user access token using refresh token."""
        from app.core.auth_jwt import verify_token
        
        try:
            decoded = verify_token(refresh_token)
            
            if decoded.get("type") != "refresh":
                raise HTTPException(
                    status_code=400, 
                    detail="Invalid refresh token"
                )
            
            claims = {
                "sub": decoded["sub"],
                "email": decoded["email"],
                "username": decoded["username"],
                "role": decoded["role"]
            }
            
            access_token = create_access_token(claims)
            new_refresh_token = create_refresh_token(claims)
            
            return {
                "access_token": access_token,
                "refresh_token": new_refresh_token,
                "token_type": "Bearer"
            }
            
        except ValueError as e:
            raise HTTPException(status_code=401, detail=str(e))

    async def get_current_user(self, user_id: int) -> User:
        """Get current user by ID from token."""
        return await self.user_service.get_user_by_id(user_id)

    async def validate_user_permissions(self, user: User, required_role: int) -> bool:
        """Validate if user has required role permissions."""
        return user.role <= required_role
