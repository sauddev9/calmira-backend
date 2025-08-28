from typing import Sequence, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, update, delete
from app.models.auth_user import User


class UserRepository:
    """Repository for user database operations."""
    
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_username(self, username: str) -> Optional[User]:
        """Get user by username."""
        result = await self.db.execute(select(User).where(User.username == username))
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def list_paginated(self, offset: int, limit: int) -> tuple[Sequence[User], int]:
        """Get paginated list of users."""
        # Get users
        users_result = await self.db.execute(
            select(User).order_by(User.created_at.desc()).offset(offset).limit(limit)
        )
        users = users_result.scalars().all()
        
        # Get total count
        total_result = await self.db.execute(select(func.count()).select_from(User))
        total = total_result.scalar()
        
        return users, total

    async def create(self, user: User) -> User:
        """Create a new user."""
        self.db.add(user)
        await self.db.flush()  # Get primary key
        return user

    async def update(self, user_id: int, values: dict) -> Optional[User]:
        """Update user by ID."""
        stmt = (
            update(User)
            .where(User.id == user_id)
            .values(**values)
            .returning(User)
        )
        result = await self.db.execute(stmt)
        updated = result.fetchone()
        return updated[0] if updated else None

    async def delete(self, user_id: int) -> bool:
        """Delete user by ID."""
        result = await self.db.execute(delete(User).where(User.id == user_id))
        return result.rowcount > 0

    async def get_all(self) -> list[User]:
        """Get all users (for admin operations)."""
        result = await self.db.execute(select(User).order_by(User.created_at.desc()))
        return result.scalars().all()
