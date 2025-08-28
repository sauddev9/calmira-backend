from typing import List
from fastapi import UploadFile, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.upload import UploadCreateResponse, UploadListResponse
from app.services.upload_service import UploadService
from app.models.upload import Upload


class UploadController:
    
    @staticmethod
    async def upload_file(file: UploadFile, user_id: int, db: AsyncSession) -> UploadCreateResponse:
        try:
            upload_service = UploadService(db)
            upload = await upload_service.upload_file(file, user_id)
            
            return UploadCreateResponse(
                success=True,
                message="File uploaded successfully",
                upload=upload
            )
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Upload failed: {str(e)}"
            )
    
    @staticmethod
    async def list_user_uploads(user_id: int, db: AsyncSession) -> UploadListResponse:
        try:
            upload_service = UploadService(db)
            uploads = await upload_service.get_user_uploads(user_id)
            
            return UploadListResponse(
                success=True,
                message="Files retrieved successfully",
                uploads=uploads,
                total=len(uploads)
            )
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to retrieve uploads: {str(e)}"
            )
    
    @staticmethod
    async def delete_upload(upload_id: int, user_id: int, db: AsyncSession) -> dict:
        try:
            upload_service = UploadService(db)
            success = await upload_service.delete_upload(upload_id, user_id)
            
            if not success:
                raise HTTPException(
                    status_code=404,
                    detail="Upload not found"
                )
            
            return {"success": True, "message": "File deleted successfully"}
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Delete failed: {str(e)}"
            )
