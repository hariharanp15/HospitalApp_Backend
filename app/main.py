from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth, doctor, patient, appointment, file, patient_files

app = FastAPI(title="Hospital_App Backend")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(doctor.router)
app.include_router(patient.router)
app.include_router(appointment.router)
app.include_router(file.router)
app.include_router(patient_files.router)

@app.get("/")
def root():
    return {"msg": "API running"}