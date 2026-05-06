from app.models.appointment import Appointment
from fastapi import HTTPException

def create_appointment(db, data):
    # 🚫 Prevent double booking
    existing = db.query(Appointment).filter(
        Appointment.doctor_id == data.doctor_id,
        Appointment.time == data.time
    ).first()

    if existing:
        raise HTTPException(400, "Slot already booked")

    appointment = Appointment(
        doctor_id=data.doctor_id,
        patient_id=data.patient_id,
        time=data.time,
        status="pending"
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return appointment


def get_all_appointments(db):
    return db.query(Appointment).all()


def get_single_appointment(db, appointment_id):
    appt = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appt:
        raise HTTPException(404, "Appointment not found")

    return appt


def update_appointment(db, appointment_id, data):
    appt = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appt:
        raise HTTPException(404, "Appointment not found")

    appt.time = data.time
    db.commit()
    db.refresh(appt)

    return appt


def cancel_appointment(db, appointment_id):
    appt = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appt:
        raise HTTPException(404, "Appointment not found")

    appt.status = "cancelled"
    db.commit()
    db.refresh(appt)

    return appt