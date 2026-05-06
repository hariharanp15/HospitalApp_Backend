from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate
from app.services.appointment_service import (
    create_appointment,
    get_all_appointments,
    get_single_appointment,
    update_appointment,
    cancel_appointment
)

router = APIRouter(prefix="/appointments", tags=["Appointments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ CREATE
@router.post("/")
def create(data: AppointmentCreate, db: Session = Depends(get_db)):
    return create_appointment(db, data)

# ✅ GET ALL
@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return get_all_appointments(db)

# ✅ GET ONE
@router.get("/{appointment_id}")
def get_one(appointment_id: int, db: Session = Depends(get_db)):
    return get_single_appointment(db, appointment_id)

# ✅ UPDATE
@router.put("/{appointment_id}")
def update(appointment_id: int, data: AppointmentUpdate, db: Session = Depends(get_db)):
    return update_appointment(db, appointment_id, data)

# ✅ CANCEL
@router.put("/{appointment_id}/cancel")
def cancel(appointment_id: int, db: Session = Depends(get_db)):
    return cancel_appointment(db, appointment_id)