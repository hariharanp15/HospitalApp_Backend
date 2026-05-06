from pydantic import BaseModel
from datetime import datetime

class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: int
    time: datetime

class AppointmentUpdate(BaseModel):
    time: datetime

class AppointmentResponse(BaseModel):
    id: int
    doctor_id: int
    patient_id: int
    time: datetime
    status: str

    class Config:
        orm_mode = True