from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.file import File as FileModel
from app.services.file_service import validate_file

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):

    content = await file.read()

    file.size = len(content)

    validate_file(file)

    new_file = FileModel(
        filename=file.filename,
        content_type=file.content_type,
        size=file.size
    )

    db.add(new_file)
    db.commit()
    db.refresh(new_file)

    return {"message": "File uploaded", "file": new_file}