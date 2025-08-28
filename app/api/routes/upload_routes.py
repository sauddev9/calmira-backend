from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.auth_db import get_auth_db
from app.schemas.upload import UploadCreateResponse, UploadListResponse
from app.api.controllers.upload_controller import UploadController
from app.core.simple_auth import get_current_user_id

router = APIRouter(prefix="/uploads", tags=["File Uploads"])


@router.post("/", response_model=UploadCreateResponse)
async def upload_file(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_auth_db),
    user_id: str = Depends(get_current_user_id)
):
    
    return await UploadController.upload_file(file, user_id, db)


@router.get("/", response_model=UploadListResponse)
async def list_uploads(
    db: AsyncSession = Depends(get_auth_db),
    user_id: str = Depends(get_current_user_id)
):

    return await UploadController.list_user_uploads(user_id, db)


@router.delete("/{upload_id}")
async def delete_upload(
    upload_id: int,
    db: AsyncSession = Depends(get_auth_db),
    user_id: str = Depends(get_current_user_id)
):

    return await UploadController.delete_upload(upload_id, user_id, db)
