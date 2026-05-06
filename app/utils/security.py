from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET = "secret"
ALGORITHM = "HS256"

def hash_password(password: str):
    return pwd.hash(password)   # ✅ remove slicing

def verify_password(password: str, hashed: str):
    return pwd.verify(password, hashed)

def create_token(data: dict):
    data["exp"] = datetime.utcnow() + timedelta(hours=2)
    return jwt.encode(data, SECRET, algorithm=ALGORITHM)