from fastapi import APIRouter, Depends, status, HTTPException

from ..repository import user
from .. import models, schemas, database
import hashlib
from passlib.context import CryptContext
from sqlalchemy.orm import Session
router = APIRouter(prefix='/user',tags=["Users"])

get_db=database.get_db



pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    sha256 = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.hash(sha256)
@router.post('/',response_model=schemas.ShowUser,status_code=status.HTTP_201_CREATED)
def create_user(request: schemas.User,db: Session = Depends(get_db)):
    return user.create_user(request,db)
    hashed_password = pwd_context.hash(request.password)
    hashed_password = hash_password(request.password)
    new_user = models.User(name=request.name, email=request.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get('/{id}',response_model=schemas.ShowUser,status_code=status.HTTP_200_OK)
def get_user(id: int, db: Session=Depends(get_db)):
    return user.get_user(id,db)
    user= db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user