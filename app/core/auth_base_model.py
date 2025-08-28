from datetime import datetime
from sqlalchemy import Integer, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql.sqltypes import DateTime
from app.core.auth_db import AuthBase


class AuthBaseModel(AuthBase):
    """Base model for authentication tables with common fields."""
    
    __abstract__ = True  # Prevents table creation for this class

    # Auto-incrementing integer primary key
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(), 
        onupdate=func.now(), 
        nullable=False
    )
