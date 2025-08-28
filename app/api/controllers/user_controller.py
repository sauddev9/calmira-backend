from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user import UserResponse
from app.services.auth_user_service import UserService


class UserController:
    
    @staticmethod
    async def get_current_user_profile(user_id: str, db: AsyncSession) -> UserResponse:
        try:
            user_service = UserService(db)
            user = await user_service.get_user_by_id(int(user_id))
            
            return UserResponse(
                success=True,
                message="Profile retrieved successfully",
                user=user
            )
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to get profile: {str(e)}"
            )
