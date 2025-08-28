from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete, desc
from app.models.upload import Upload


class UploadRepository:
    """Repository for upload database operations."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_upload(
        self,
        user_id: str,
        filename: str,
        storage_url: str
    ) -> Upload:
        """Create a new upload record."""
        upload = Upload(
            user_id=user_id,
            filename=filename,
            storage_url=storage_url
        )
        
        self.db.add(upload)
        await self.db.commit()
        await self.db.refresh(upload)
        return upload
    
    async def get_uploads_by_user(self, user_id: str  ) -> List[Upload]:
        """Get all uploads for a specific user."""
        query = select(Upload).where(
            Upload.user_id == user_id
        ).order_by(desc(Upload.id))
        
        result = await self.db.execute(query)
        return list(result.scalars().all())
    
    async def get_upload_by_id(self, upload_id: int, user_id: int ) -> Optional[Upload]:
        """Get upload by ID and user ID."""
        query = select(Upload).where(
            Upload.id == upload_id,
            Upload.user_id == user_id
        )
        
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
    
    async def delete_upload(self, upload_id: int, user_id: int ) -> bool:
        """Delete upload record."""
        query = delete(Upload).where(
            Upload.id == upload_id,
            Upload.user_id == user_id
        )
        
        result = await self.db.execute(query)
        await self.db.commit()
        return result.rowcount > 0
