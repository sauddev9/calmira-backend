import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "minio-api.app.medizinzumselbermachen.de")
    MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
    MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "ox77bamz4iytfpjf")
    MINIO_BUCKET_NAME = os.getenv("MINIO_BUCKET_NAME", "dmso")
    MINIO_SECURE = os.getenv("MINIO_SECURE", "true").lower() == "true"
    
    # Supabase settings
    SUPABASE_URL = os.getenv("SUPABASE_URL", "")
    SUPABASE_KEY = os.getenv("SUPABASE_ANON_KEY", "")
    
    MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", "1000")) * 1024 * 1024  
    ALLOWED_EXTENSIONS = {
        "pdf": ["pdf"],
        "audio": ["mp3", "wav", "ogg", "m4a", "flac"],
        "video": ["mp4", "avi", "mov", "mkv", "wmv", "flv"]
    }

settings = Settings()



