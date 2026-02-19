from sqlalchemy.orm import Session
from .. import models, schemas,database
from fastapi import APIRouter, Depends, status, HTTPException, Response

from passlib.context import CryptContext
import hashlib

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    sha256 = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.hash(sha256)

def create_user(db: Session, request: schemas.User):
    hashed_password = pwd_context.hash(request.password)
    hashed_password = hash_password(request.password)
    new_user = models.User(name=request.name, email=request.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_user(id: int, db: Session):
    user= db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user