from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.auth_db import get_auth_db
from app.schemas.user import UserResponse
from app.services.auth_user_repository import UserRepository
from app.core.simple_auth import get_current_user_id

router = APIRouter(prefix="/me", tags=["Current User"])


@router.get("/", response_model=UserResponse)
async def get_current_user_profile(
    db: AsyncSession = Depends(get_auth_db),
    user_id: str = Depends(get_current_user_id)
):
    """Get current authenticated user's profile."""
    try:
        # Convert string to int for user lookup
        user_id_int = int(user_id)
        
        # Get user from database
        user_repository = UserRepository(db)
        user = await user_repository.get_by_id(user_id_int)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return UserResponse(
            success=True,
            message="Profile retrieved successfully",
            user=user
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get profile: {str(e)}"
        )