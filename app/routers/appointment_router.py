from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.utils.response import success_response

from app.services.appointment_service import (
    create_appointment,
    update_status,
    filter_appointments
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


# ✅ BACKGROUND TASK FUNCTION
def send_confirmation_email(email: str):
    print(f"📧 Confirmation email sent to {email}")


# 🧑 PATIENT BOOKS APPOINTMENT
@router.post("/appointment")
def book_appointment(
    doctor_id: int,
    patient_id: int,
    time: str,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(require_role("Patient"))
):

    appointment = create_appointment(
        db,
        doctor_id,
        patient_id,
        time
    )

    # ✅ Run async background task
    background_tasks.add_task(
        send_confirmation_email,
        "patient@gmail.com"
    )

    return success_response(
        "Appointment booked successfully",
        appointment
    )


# 👨‍⚕️ DOCTOR UPDATES STATUS
@router.put("/appointment/{appointment_id}/status")
def change_status(
    appointment_id: int,
    status: str,
    db: Session = Depends(get_db),
    user=Depends(require_role("Doctor"))
):

    updated = update_status(db, appointment_id, status)

    return success_response(
        "Appointment status updated successfully",
        updated
    )


# 🔍 FILTER + PAGINATION + SORTING
@router.get("/appointments")
def get_appointments(
    date: str = None,
    status: str = None,
    user_id: int = None,
    skip: int = 0,
    limit: int = 10,
    sort: str = "asc",
    db: Session = Depends(get_db)
):

    appointments = filter_appointments(
        db,
        date,
        status,
        user_id,
        skip,
        limit,
        sort
    )

    return success_response(
        "Appointments fetched successfully",
        appointments
    )