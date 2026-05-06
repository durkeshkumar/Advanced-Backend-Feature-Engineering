from fastapi import FastAPI
from app.database import Base, engine, SessionLocal
from app.models.user import User
from app.utils.security import hash_password

from app.routers.user_router import router as user_router
from app.routers.auth_router import router as auth_router
from app.routers import appointment_router
from app.routers import file_router
from app.models.file import File

from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.utils.exception_handler import (
    http_exception_handler,
    validation_exception_handler,
    general_exception_handler
)


app = FastAPI()

# ✅ Register Global Exception Handlers
app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

# ✅ Create tables
Base.metadata.create_all(bind=engine)


# ✅ CREATE DEFAULT ADMIN (VERY IMPORTANT)
def create_admin():
    db = SessionLocal()

    admin = db.query(User).filter(User.email == "admin@gmail.com").first()

    if not admin:
        new_admin = User(
            email="admin@gmail.com",
            password=hash_password("admin123"),
            role="Admin"
        )
        db.add(new_admin)
        db.commit()
        print("✅ Admin created successfully")

    db.close()


# ✅ Call function
create_admin()


# ✅ Include routers
app.include_router(user_router)
app.include_router(auth_router)
app.include_router(appointment_router.router)
app.include_router(file_router.router)