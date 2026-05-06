from fastapi import UploadFile, HTTPException

ALLOWED_TYPES = ["image/png", "image/jpeg"]
MAX_SIZE = 2 * 1024 * 1024  # 2MB

def validate_file(file: UploadFile):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Invalid file type")

    contents = file.file.read()
    if len(contents) > MAX_SIZE:
        raise HTTPException(400, "File too large")

    file.file.seek(0)
    return True