from fastapi import HTTPException

ALLOWED_TYPES = ["image/png", "image/jpeg"]
MAX_SIZE = 2 * 1024 * 1024  # 2MB

def validate_file(file):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Invalid file type")

    if file.size > MAX_SIZE:
        raise HTTPException(status_code=400, detail="File too large")