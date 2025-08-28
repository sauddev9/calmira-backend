from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.auth_db import get_auth_db
from app.schemas.auth import LoginRequest, SignupRequest, RefreshRequest, Token, AuthResponse
from app.api.controllers.auth_controller import AuthController

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=AuthResponse)
async def signup(
    payload: SignupRequest, 
    db: AsyncSession = Depends(get_auth_db)
):
  
    return await AuthController.signup(payload, db)

@router.post("/login", response_model=Token)
async def login(
    payload: LoginRequest, 
    db: AsyncSession = Depends(get_auth_db)
):

    return await AuthController.login(payload, db)


@router.post("/refresh", response_model=Token)
async def refresh_token(
    payload: RefreshRequest, 
    db: AsyncSession = Depends(get_auth_db)
):

    return await AuthController.refresh_token(payload, db)

