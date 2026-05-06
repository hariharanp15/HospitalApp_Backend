from fastapi import APIRouter, UploadFile, File
from app.utils.file_handler import validate_file

router = APIRouter(prefix="/patients", tags=["Patient Files"])

@router.post("/{patient_id}/upload")
def upload(patient_id: int, file: UploadFile = File(...)):
    validate_file(file)
    return {"msg": "uploaded"}

@router.get("/{patient_id}/files")
def list_files(patient_id: int):
    return {"files": []}

@router.get("/{patient_id}/files/{file_id}/download")
def download():
    return {"msg": "download"}

@router.delete("/{patient_id}/files/{file_id}")
def delete():
    return {"msg": "deleted"}