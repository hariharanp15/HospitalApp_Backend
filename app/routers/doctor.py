from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.doctor import Doctor

router = APIRouter(prefix="/doctors", tags=["Doctors"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE
@router.post("/")
def create_doctor(name: str, specialization: str, db: Session = Depends(get_db)):
    doctor = Doctor(name=name, specialization=specialization)
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor

# GET ALL
@router.get("/")
def get_doctors(db: Session = Depends(get_db)):
    return db.query(Doctor).all()

# GET ONE
@router.get("/{doctor_id}")
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(404, "Doctor not found")

    return doctor

# UPDATE
@router.put("/{doctor_id}")
def update_doctor(doctor_id: int, name: str, specialization: str, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(404, "Doctor not found")

    doctor.name = name
    doctor.specialization = specialization
    db.commit()
    db.refresh(doctor)

    return doctor

# DELETE ✅
@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(404, "Doctor not found")

    db.delete(doctor)
    db.commit()

    return {"message": "Doctor deleted successfully"}

# ACTIVATE / DEACTIVATE
@router.patch("/{doctor_id}/activate")
def toggle_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(404, "Doctor not found")

    doctor.is_active = not doctor.is_active
    db.commit()
    db.refresh(doctor)

    return doctor