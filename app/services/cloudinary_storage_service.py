import uuid
from typing import Tuple
from fastapi import UploadFile, HTTPException
import cloudinary
import cloudinary.uploader
from app.core.auth_config import auth_settings


class CloudinaryStorageService:
    """Service for handling Cloudinary storage operations."""
    
    def __init__(self):
        # Configure Cloudinary
        cloudinary.config(
            cloud_name=auth_settings.CLOUDINARY_CLOUD_NAME,
            api_key=auth_settings.CLOUDINARY_API_KEY,
            api_secret=auth_settings.CLOUDINARY_API_SECRET
        )
    
    def validate_file(self, file: UploadFile) -> None:
        """Validate uploaded file type and size."""
        if file.size and file.size > 10 * 1024 * 1024:  # 10MB
            raise HTTPException(status_code=400, detail="File size must be less than 10MB")
        
        allowed_types = ["application/pdf", "image/jpeg", "image/jpg", "image/png"]
        if file.content_type not in allowed_types:
            raise HTTPException(status_code=400, detail="Only PDF, JPG, and PNG files are allowed")
    
    async def upload_file(self, file: UploadFile, user_id: int) -> Tuple[str, str]:
        """Upload file to Cloudinary."""
        try:
            self.validate_file(file)
            
            # Generate unique public ID
            unique_id = f"user_{user_id}/{uuid.uuid4()}"
            
            # Read file content
            file_content = await file.read()
            
            # Upload to Cloudinary
            result = cloudinary.uploader.upload(
                file_content,
                public_id=unique_id,
                resource_type="auto",  # Auto-detect file type
                folder=f"uploads/user_{user_id}"
            )
            
            # Return URL and public ID
            storage_url = result["secure_url"]
            storage_path = result["public_id"]
            
            return storage_url, storage_path
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"File upload failed: {str(e)}"
            )
    
    def delete_file(self, storage_path: str) -> bool:
        """Delete file from Cloudinary."""
        try:
            result = cloudinary.uploader.destroy(storage_path)
            return result.get("result") == "ok"
        except Exception as e:
            print(f"Failed to delete file {storage_path}: {str(e)}")
            return False


def get_cloudinary_storage_service() -> CloudinaryStorageService:
    """Get Cloudinary storage service instance."""
    return CloudinaryStorageService()
