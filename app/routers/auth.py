from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.utils.security import hash_password, verify_password, create_token
from app.utils.dependencies import require_role
from app.models.user import User
from app.schemas.auth import RegisterSchema, LoginSchema

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ REGISTER
@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):

    # Check existing user
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(400, "User already exists")

    user = User(
        email=data.email,
        password=hash_password(data.password),
        role=data.role
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "message": "User registered",
        "role": user.role
    }


# ✅ LOGIN
@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == data.email).first()

    if not user:
        raise HTTPException(404, "User not found")

    # 🔐 Check password
    if not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid password")

    token = create_token({
        "sub": user.email,
        "role": user.role
    })

    return {
        "access_token": token,
        "role": user.role
    }


@router.post("/forgot-password")
def forgot(email: str):
    token = create_reset_token(email)
    return {"reset_token": token}


@router.post("/reset-password")
def reset(token: str, new_password: str, db: Session = Depends(get_db)):
    data = verify_token(token)

    user = db.query(User).filter(User.email == data["sub"]).first()

    user.password = hash_password(new_password)
    db.commit()

    return {"msg": "Password updated"}

@router.get("/admin-only")
def admin_data(user=Depends(require_role("admin"))):
    return {"msg": "Only admin allowed"}