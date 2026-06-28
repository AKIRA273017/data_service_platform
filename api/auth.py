from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

SECRET_KEY = "DataNovaSuperSecretKey"
ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

# 記憶體模擬使用者資料庫
USER_DB = {}

def get_password_hash(password):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

@router.post("/register")
def register(username: str, password: str):
    if username in USER_DB:
        raise HTTPException(status_code=400, detail="此帳號已被註冊")
    USER_DB[username] = {
        "username": username,
        "password_hash": get_password_hash(password)
    }
    return {"status": "success", "message": "註冊成功！請點擊安全登入"}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = USER_DB.get(form_data.username)
    if not user or not verify_password(form_data.password, user["password_hash"]):
        raise HTTPException(status_code=400, detail="帳號或密碼錯誤")
    
    access_token_expires = timedelta(minutes=30)
    expire = datetime.utcnow() + access_token_expires
    payload = {"sub": form_data.username, "exp": expire}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    
    return {"access_token": token, "token_type": "bearer"}