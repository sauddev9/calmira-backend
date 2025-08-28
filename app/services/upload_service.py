from typing import List
from fastapi import UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.upload import Upload
from app.services.upload_repository import UploadRepository
from app.services.cloudinary_storage_service import get_cloudinary_storage_service


class UploadService:
    """Service for handling file upload operations."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.upload_repository = UploadRepository(db)
        self.storage_service = get_cloudinary_storage_service()
    
    async def upload_file(self, file: UploadFile, user_id: int) -> Upload:
        """Upload file and save metadata to database."""
        try:
            storage_url, storage_path = await self.storage_service.upload_file(file, user_id)
            
            # Save metadata to database
            upload = await self.upload_repository.create_upload(
                user_id=str(user_id),
                filename=file.filename or "unknown",
                storage_url=storage_url
            )
            
            return upload
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Upload failed: {str(e)}"
            )
    
    async def get_user_uploads(self, user_id: int) -> List[Upload]:
        """Get all uploads for a user."""
        return await self.upload_repository.get_uploads_by_user(str(user_id))
    
    async def delete_upload(self, upload_id: int, user_id: int) -> bool:
        """Delete upload file and database record."""
        try:
            upload = await self.upload_repository.get_upload_by_id(upload_id, user_id)
            if not upload:
                raise HTTPException(
                    status_code=404,
                    detail="Upload not found"
                )
            
            self.storage_service.delete_file(upload.storage_path)
            
            success = await self.upload_repository.delete_upload(upload_id, user_id)
            
            return success
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Delete failed: {str(e)}"
            )
