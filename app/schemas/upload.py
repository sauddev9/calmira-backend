from pydantic import BaseModel, Field
from typing import List


class UploadResponse(BaseModel):
    """Response schema for uploaded file."""
    id: int
    filename: str
    storage_url: str
    
    class Config:
        from_attributes = True


class UploadListResponse(BaseModel):
    """Response schema for list of uploads."""
    success: bool = True
    message: str = "Files retrieved successfully"
    uploads: List[UploadResponse]
    total: int


class UploadCreateResponse(BaseModel):
    """Response schema for successful file upload."""
    success: bool = True
    message: str = "File uploaded successfully"
    upload: UploadResponse
