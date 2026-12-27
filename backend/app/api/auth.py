from datetime import datetime, timedelta, timezone

import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import SECRET_KEY
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserRead

import os

router = APIRouter(prefix="/auth", tags=["auth"])
password_hasher = PasswordHash.recommended()
bearer = HTTPBearer()


@router.post("/register", response_model=UserRead, status_code=201)

def register(data: UserCreate, db: Session = Depends(get_db)):

    if os.getenv("ALLOW_REGISTRATION", "true") != "true":
        raise HTTPException(status_code=403, detail="Registration is closed")
    
    user = User(
        email=data.email.lower(),
        password_hash=password_hasher.hash(data.password),
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Email already registered")
    db.refresh(user)
    return user


@router.post("/login")
def login(data: UserCreate, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == data.email.lower()))
    if not user or not password_hasher.verify(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Wrong email or password")
    expires = datetime.now(timezone.utc) + timedelta(hours=1)
    token = jwt.encode(
        {"sub": str(user.id), "exp": expires}, SECRET_KEY, algorithm="HS256"
    )
    return {"access_token": token, "token_type": "bearer"}


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
    db: Session = Depends(get_db),
):
    try:
        payload = jwt.decode(
            credentials.credentials, SECRET_KEY, algorithms=["HS256"]
        )
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    user = db.get(User, int(payload["sub"]))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user


@router.get("/me", response_model=UserRead)
def me(user: User = Depends(get_current_user)):
    return user