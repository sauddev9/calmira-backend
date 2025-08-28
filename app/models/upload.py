from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, declarative_base

# Create a simple base without timestamps
Base = declarative_base()

class Upload(Base):
    """Upload model for storing file metadata."""
    
    __tablename__ = "uploads"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    
    # User ID (logical relationship, no foreign key constraint)
    user_id: Mapped[str] = mapped_column(
        String(50), nullable=False, index=True
    )
    
    # File metadata
    filename: Mapped[str] = mapped_column(
        String(255), nullable=False
    )
    
    # Storage information
    storage_url: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    def __repr__(self):
        return f"<Upload(id={self.id}, filename='{self.filename}', user_id={self.user_id})>"
