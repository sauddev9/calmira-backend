import enum
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, declarative_base

# Create a simple base without timestamps for users
Base = declarative_base()


class RoleEnum(int, enum.Enum):
    """User role enumeration with hierarchical access levels."""
    admin = 10    # Full access - highest priority
    user = 20     # Standard user access
    guest = 100   # Limited access - lowest priority


class User(Base):
    """User model for authentication and authorization."""
    
    __tablename__ = "users"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    # User identification fields
    username: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False, index=True
    )
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False, index=True
    )
    
    # Security fields
    password_hash: Mapped[str] = mapped_column(
        String(255), nullable=False
    )
    
    # Authorization fields
    role: Mapped[RoleEnum] = mapped_column(
        Integer, nullable=False, default=RoleEnum.user
    )

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}', role={self.role})>"
