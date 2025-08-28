from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.auth_config import auth_settings

AUTH_DATABASE_URL = auth_settings.DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")

auth_engine = create_async_engine(
    AUTH_DATABASE_URL, 
    echo=True,  
    future=True
)

# Session maker for authentication
auth_async_session_maker = sessionmaker(
    bind=auth_engine,
    expire_on_commit=False,
    class_=AsyncSession,
)

AuthBase = declarative_base()

async def get_auth_db() -> AsyncSession:
    """Get authentication database session."""
    async with auth_async_session_maker() as session:
        try:
            yield session
        finally:
            await session.close()
