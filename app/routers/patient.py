from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.patient import Patient

router = APIRouter(prefix="/patients", tags=["Patients"])

def get_db():
    db = SessionLocal()
    yield db
    db.close()

@router.post("/")
def create(name: str, age: int, db: Session = Depends(get_db)):
    p = Patient(name=name, age=age)
    db.add(p)
    db.commit()
    return p

@router.get("/")
def list(db: Session = Depends(get_db)):
    return db.query(Patient).all()