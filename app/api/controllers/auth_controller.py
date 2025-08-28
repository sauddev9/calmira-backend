from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.auth import LoginRequest, SignupRequest, RefreshRequest, Token, AuthResponse
from app.services.auth_service import AuthService
from app.services.auth_user_service import UserService


class AuthController:
    @staticmethod
    async def signup(payload: SignupRequest, db: AsyncSession) -> AuthResponse:
        """Handle user signup."""
        try:
            user_service = UserService(db)
            
            user = await user_service.create_user(
                username=payload.username,
                email=payload.email,
                password=payload.password
            )
            
            return AuthResponse(
                success=True,
                message=f"User '{user.username}' created successfully",
                data={
                    "user_id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role": user.role
                }
            )
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create user: {str(e)}"
            )
    
    @staticmethod
    async def login(payload: LoginRequest, db: AsyncSession) -> Token:
        """Handle user login."""
        try:
            auth_service = AuthService(db)
            
            result = await auth_service.login_user(
                email=payload.email,
                password=payload.password
            )
            
            return Token(
                access_token=result["access_token"],
                refresh_token=result["refresh_token"],
                token_type=result["token_type"]
            )
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Login failed: {str(e)}"
            )
    
    @staticmethod
    async def refresh_token(payload: RefreshRequest, db: AsyncSession) -> Token:
        try:
            auth_service = AuthService(db)
            
            result = await auth_service.refresh_user_tokens(payload.refresh_token)
            
            return Token(
                access_token=result["access_token"],
                refresh_token=result["refresh_token"],
                token_type=result["token_type"]
            )
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Token refresh failed: {str(e)}"
            )
    
    @staticmethod
    async def setup_admin(db: AsyncSession) -> AuthResponse:
        """Handle admin user setup."""
        try:
            user_service = UserService(db)
            
            admin_user = await user_service.create_admin_user()
            
            return AuthResponse(
                success=True,
                message=f"Admin user '{admin_user.username}' is ready",
                data={
                    "user_id": admin_user.id,
                    "username": admin_user.username,
                    "email": admin_user.email,
                    "role": admin_user.role
                }
            )
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to setup admin user: {str(e)}"
            )
