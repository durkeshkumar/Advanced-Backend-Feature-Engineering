from datetime import datetime, timedelta
from fastapi import HTTPException
from app.models.appointment import Appointment
from app.utils.constants import APPOINTMENT_STATUS


# ✅ CREATE APPOINTMENT
def create_appointment(db, doctor_id, patient_id, time):

    appointment_time = datetime.fromisoformat(time)

    # ❗ Future validation
    if appointment_time <= datetime.now():
        raise HTTPException(status_code=400, detail="Appointment must be in future")

    # ❗ Double booking
    existing = db.query(Appointment).filter(
        Appointment.doctor_id == doctor_id,
        Appointment.time == appointment_time
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Doctor already booked")

    # ❗ Overlapping check
    overlapping = db.query(Appointment).filter(
        Appointment.doctor_id == doctor_id,
        Appointment.time.between(
            appointment_time - timedelta(minutes=30),
            appointment_time + timedelta(minutes=30)
        )
    ).first()

    if overlapping:
        raise HTTPException(status_code=400, detail="Time slot overlaps")

    appointment = Appointment(
        doctor_id=doctor_id,
        patient_id=patient_id,
        time=appointment_time,
        status="Pending"
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return appointment


# ✅ UPDATE STATUS
def update_status(db, appointment_id, status):

    # ❗ Validate status
    if status not in APPOINTMENT_STATUS:
        raise HTTPException(status_code=400, detail="Invalid status")

    appointment = db.query(Appointment).filter(
        Appointment.id == appointment_id
    ).first()

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    # ❌ Cannot modify completed
    if appointment.status == "Completed":
        raise HTTPException(status_code=400, detail="Cannot modify completed appointment")

    # ✅ Status transitions
    if appointment.status == "Pending":
        if status not in ["Approved", "Rejected"]:
            raise HTTPException(status_code=400, detail="Pending → Approved/Rejected only")

    elif appointment.status == "Approved":
        if status != "Completed":
            raise HTTPException(status_code=400, detail="Approved → Completed only")

    elif appointment.status == "Rejected":
        raise HTTPException(status_code=400, detail="Rejected cannot be changed")

    appointment.status = status
    db.commit()
    db.refresh(appointment)

    return appointment


# ✅ FILTER + PAGINATION + SORTING
def filter_appointments(
    db,
    date=None,
    status=None,
    user_id=None,
    skip=0,
    limit=10,
    sort="asc"
):

    query = db.query(Appointment)

    # 📅 Filter by date
    if date:
        query = query.filter(
            Appointment.time.contains(date)
        )

    # 📌 Filter by status
    if status:
        query = query.filter(
            Appointment.status == status
        )

    # 👤 Filter by doctor/patient
    if user_id:
        query = query.filter(
            (Appointment.doctor_id == user_id) |
            (Appointment.patient_id == user_id)
        )

    # ↕ Sorting
    if sort == "desc":
        query = query.order_by(Appointment.time.desc())
    else:
        query = query.order_by(Appointment.time.asc())

    # 📄 Pagination
    return query.offset(skip).limit(limit).all()