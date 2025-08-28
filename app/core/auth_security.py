from passlib.context import CryptContext
import hashlib
import secrets

# Use sha256_crypt directly to avoid bcrypt backend issues
pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    """Hash a password using sha256_crypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def generate_salt() -> str:
    """Generate a random salt for additional security."""
    return secrets.token_hex(16)
