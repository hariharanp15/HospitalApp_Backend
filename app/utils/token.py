from jose import jwt
from datetime import datetime, timedelta

SECRET = "secret"

def create_reset_token(email: str):
    return jwt.encode(
        {"sub": email, "exp": datetime.utcnow() + timedelta(minutes=15)},
        SECRET,
        algorithm="HS256"
    )

def verify_token(token: str):
    return jwt.decode(token, SECRET, algorithms=["HS256"])