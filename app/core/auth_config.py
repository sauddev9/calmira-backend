import os
from pydantic_settings import BaseSettings
from pydantic import Field


class AuthSettings(BaseSettings):
    """Authentication-specific configuration settings."""
    
    DATABASE_URL: str = Field(default="postgresql://postgres:toKOhdffVSNfYEIAkyXRFhqWWDIvyMVn@switchyard.proxy.rlwy.net:34951/railway")
    
    DB_HOST: str = Field(default="localhost")
    DB_PORT: int = Field(default=5432)
    DB_USER: str = Field(default="postgres")
    DB_PASSWORD: str = Field(default="admin")
    DB_NAME: str = Field(default="postgres")
    
    JWT_SECRET_KEY: str = Field(
        default="34a49105685425338bd76601755b5d1f",
        description="JWT secret key for token signing"
    )
    JWT_ALGORITHM: str = Field(default="HS256")
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60)
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=7)
    
    ADMIN_EMAIL: str = Field(default="calmira@gmail.com")
    ADMIN_USERNAME: str = Field(default="admin")
    ADMIN_PASSWORD: str = Field(default="admin123")
    
    CLOUDINARY_CLOUD_NAME: str = Field(default="dppomdhkb", description="Cloudinary cloud name")
    CLOUDINARY_API_KEY: str = Field(default="361968141834639", description="Cloudinary API key")
    CLOUDINARY_API_SECRET: str = Field(default="5ShOxHOvhUIxJwftLtXM5wi74Sw", description="Cloudinary API secret")
    
    OPENAI_API_KEY: str = Field(default="", description="OpenAI API key (optional)")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "ignore"  


auth_settings = AuthSettings()
