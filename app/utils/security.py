from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "secret"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password[:72])


def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


# 🔐 Login token
def create_token(user):
    data = {
        "id": user.id,
        "sub": user.email,
        "role": user.role
    }
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


# 🔁 Forgot password token (expiry = 15 mins)
def create_reset_token(email: str):
    data = {
        "sub": email,
        "exp": datetime.utcnow() + timedelta(minutes=15)
    }
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


# 🔍 Verify reset token
def verify_reset_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except:
        return None