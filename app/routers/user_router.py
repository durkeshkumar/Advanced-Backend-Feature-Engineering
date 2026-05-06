from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.user import UserCreate

from app.services.user_service import (
    create_user,
    search_doctors
)

from app.utils.dependencies import require_role

router = APIRouter()


# ✅ DB CONNECTION
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔐 ONLY ADMIN CAN CREATE USERS
@router.post("/admin/create-user")
def create_user_by_admin(
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("Admin"))
):
    return create_user(db, user)


# 🔐 ADMIN TEST API
@router.get("/admin-only")
def admin_data(
    user=Depends(require_role("Admin"))
):
    return {
        "success": True,
        "message": "Welcome Admin"
    }


# 🔍 SEARCH DOCTORS
@router.get("/doctors")
def get_doctors(
    name: str = None,
    specialization: str = None,
    db: Session = Depends(get_db)
):

    doctors = search_doctors(
        db,
        name,
        specialization
    )

    return {
        "success": True,
        "message": "Doctors fetched successfully",
        "data": doctors
    }