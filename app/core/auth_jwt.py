from datetime import datetime, timedelta
from typing import Any, Union, Optional
import jwt
from app.core.auth_config import auth_settings


def create_access_token(data: dict, expires_delta: Union[timedelta, None] = None) -> str:
    """Create an access token with the specified data and expiry."""
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=auth_settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire, "type": "access"})
    return jwt.encode(
        to_encode, 
        auth_settings.JWT_SECRET_KEY, 
        algorithm=auth_settings.JWT_ALGORITHM
    )


def create_refresh_token(data: dict, expires_delta: Union[timedelta, None] = None) -> str:
    """Create a refresh token with the specified data and expiry."""
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta or timedelta(days=auth_settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS)
    )
    to_encode.update({"exp": expire, "type": "refresh"})
    return jwt.encode(
        to_encode, 
        auth_settings.JWT_SECRET_KEY, 
        algorithm=auth_settings.JWT_ALGORITHM
    )


def verify_token(token: str) -> dict[str, Any]:
    """Verify and decode a JWT token."""
    try:
        return jwt.decode(
            token, 
            auth_settings.JWT_SECRET_KEY, 
            algorithms=[auth_settings.JWT_ALGORITHM]
        )
    except jwt.ExpiredSignatureError:
        raise ValueError("Token expired")
    except jwt.InvalidTokenError as e:
        raise ValueError(f"Invalid token: {e}")


def decode_token_from_header(authorization: str) -> Optional[dict[str, Any]]:
    """Extract and decode token from Authorization header."""
    try:
        if not authorization or not authorization.startswith("Bearer "):
            return None
        
        token = authorization.replace("Bearer ", "")
        return verify_token(token)
    except Exception:
        return None
