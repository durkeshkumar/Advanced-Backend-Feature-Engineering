from fastapi import HTTPException
from app.models.user import User
from app.utils.security import hash_password
from app.utils.constants import ROLES



# ✅ CREATE USER
def create_user(db, user):

    # Validate role
    if user.role not in ROLES:
        raise HTTPException(status_code=400, detail="Invalid role")

    # Create user
    new_user = User(
        email=user.email,
        password=hash_password(user.password),
        role=user.role,
        specialization=user.specialization if hasattr(user, "specialization") else None
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ✅ SEARCH DOCTORS
def search_doctors(
    db,
    name=None,
    specialization=None,
    skip=0,
    limit=10,
    sort="asc"
):

    query = db.query(User).filter(User.role == "Doctor")

    # 🔍 Search by name/email
    if name:
        query = query.filter(
            User.email.ilike(f"%{name}%")
        )

    # 🔍 Search by specialization
    if specialization:
        query = query.filter(
            User.specialization.ilike(f"%{specialization}%")
        )

    # ↕ Sorting
    if sort == "desc":
        query = query.order_by(User.id.desc())
    else:
        query = query.order_by(User.id.asc())

    # 📄 Pagination
    return query.offset(skip).limit(limit).all()


# 🔍 SEARCH DOCTORS
def search_doctors(
    db,
    name: str = None,
    specialization: str = None
):

    query = db.query(User).filter(User.role == "Doctor")

    if name:
        query = query.filter(User.email.ilike(f"%{name}%"))

    if specialization:
        query = query.filter(
            User.specialization.ilike(f"%{specialization}%")
        )

    return query.all()