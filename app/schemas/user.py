from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from app.models.auth_user import RoleEnum


class UserBase(BaseModel):
    """Base user schema with common fields."""
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    role: RoleEnum = RoleEnum.user


class UserCreate(UserBase):
    """Schema for creating a new user."""
    password: str = Field(min_length=6, max_length=128)


class UserUpdate(BaseModel):
    """Schema for updating user information."""
    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    role: Optional[RoleEnum] = None
    password: Optional[str] = Field(default=None, min_length=6, max_length=128)


class UserOut(BaseModel):
    """Schema for user output (excluding sensitive data)."""
    id: int
    username: str
    email: EmailStr
    role: RoleEnum

    class Config:
        from_attributes = True  


class UserListResponse(BaseModel):
    """Schema for paginated user list response."""
    users: List[UserOut]
    total: int
    page: int
    size: int
    message: str = "Users retrieved successfully"


class UserResponse(BaseModel):
    """Schema for single user response."""
    success: bool
    message: str
    user: Optional[UserOut] = None
