from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.core.auth_security import get_password_hash
from app.models.auth_user import User, RoleEnum
from app.services.auth_user_repository import UserRepository


class UserService:
    """Service for user management operations."""
    
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)
        self.db = db

    async def create_user(
        self, 
        username: str, 
        email: str, 
        password: str, 
        role: RoleEnum = RoleEnum.user
    ) -> User:
        """Create a new user with validation."""
        if await self.repo.get_by_username(username):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Username already taken"
            )
        
        if await self.repo.get_by_email(email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Email already in use"
            )

        user = User(
            username=username,
            email=email,
            password_hash=get_password_hash(password),
            role=role,
        )
        
        await self.repo.create(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def update_user(self, user_id: int, values: dict) -> User:
        """Update user information."""
        if "password" in values and values["password"]:
            values["password_hash"] = get_password_hash(values.pop("password"))

        if "email" in values and values["email"]:
            existing = await self.repo.get_by_email(values["email"])
            if existing and existing.id != user_id:
                raise HTTPException(
                    status_code=400, 
                    detail="Email already in use"
                )

        updated = await self.repo.update(user_id, values)
        if not updated:
            raise HTTPException(status_code=404, detail="User not found")
        
        await self.db.commit()
        return updated

    async def delete_user(self, user_id: int) -> None:
        """Delete a user."""
        ok = await self.repo.delete(user_id)
        await self.db.commit()
        if not ok:
            raise HTTPException(status_code=404, detail="User not found")

    async def get_user_by_id(self, user_id: int) -> User:
        """Get user by ID."""
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    async def get_user_by_email(self, email: str) -> User:
        """Get user by email."""
        user = await self.repo.get_by_email(email)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    async def list_users_paginated(self, page: int, size: int) -> tuple[list[User], int]:
        """Get paginated list of users."""
        offset = (page - 1) * size
        return await self.repo.list_paginated(offset, size)

    async def create_admin_user(self) -> User:
        """Create the default admin user if it doesn't exist."""
        from app.core.auth_config import auth_settings
        
        existing_admin = await self.repo.get_by_email(auth_settings.ADMIN_EMAIL)
        if existing_admin:
            return existing_admin
        
        admin_user = await self.create_user(
            username=auth_settings.ADMIN_USERNAME,
            email=auth_settings.ADMIN_EMAIL,
            password=auth_settings.ADMIN_PASSWORD,
            role=RoleEnum.admin
        )
        
        return admin_user
