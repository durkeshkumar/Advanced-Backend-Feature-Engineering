from fastapi import Depends, HTTPException
from jose import jwt
from fastapi.security import HTTPBearer

security = HTTPBearer()

SECRET_KEY = "secret"
ALGORITHM = "HS256"


def get_current_user(token=Depends(security)):
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        print("TOKEN PAYLOAD:", payload)   # 🔍 debug
        return payload
    except Exception as e:
        print("JWT ERROR:", e)
        raise HTTPException(status_code=401, detail="Invalid token")


def require_role(role: str):
    def role_checker(user=Depends(get_current_user)):
        if user.get("role") != role:
            raise HTTPException(status_code=403, detail="Access denied")
        return user
    return role_checker