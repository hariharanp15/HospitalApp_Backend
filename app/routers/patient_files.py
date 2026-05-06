import os
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.utils.file_handler import validate_file
from app.models.file import File as FileModel

router = APIRouter(prefix="/patients", tags=["Patient Files"])

UPLOAD_DIR = "uploads"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ UPLOAD
@router.post("/{patient_id}/upload")
def upload(patient_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    
    validate_file(file)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # save file to disk
    with open(file_path, "wb") as f:
        f.write(file.file.read())

    db_file = FileModel(
        patient_id=patient_id,
        filename=file.filename,
        filepath=file_path,
        content_type=file.content_type
    )

    db.add(db_file)
    db.commit()
    db.refresh(db_file)

    return {"msg": "File uploaded", "file_id": db_file.id}


# ✅ LIST FILES
@router.get("/{patient_id}/files")
def list_files(patient_id: int, db: Session = Depends(get_db)):

    files = db.query(FileModel).filter(FileModel.patient_id == patient_id).all()

    return files


# ✅ DOWNLOAD
@router.get("/{patient_id}/files/{file_id}/download")
def download(patient_id: int, file_id: int, db: Session = Depends(get_db)):

    file = db.query(FileModel).filter(
        FileModel.id == file_id,
        FileModel.patient_id == patient_id
    ).first()

    if not file:
        raise HTTPException(404, "File not found")

    if not os.path.exists(file.filepath):
        raise HTTPException(404, "File missing on server")

    return FileResponse(path=file.filepath, filename=file.filename)


# ✅ DELETE
@router.delete("/{patient_id}/files/{file_id}")
def delete(patient_id: int, file_id: int, db: Session = Depends(get_db)):

    file = db.query(FileModel).filter(
        FileModel.id == file_id,
        FileModel.patient_id == patient_id
    ).first()

    if not file:
        raise HTTPException(404, "File not found")

    # delete from disk
    if os.path.exists(file.filepath):
        os.remove(file.filepath)

    db.delete(file)
    db.commit()

    return {"msg": "File deleted"}