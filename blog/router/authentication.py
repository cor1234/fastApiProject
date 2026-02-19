
from fastapi import APIRouter, Depends, status, HTTPException
from .. import schemas,database,models,token
# from blog import schemas
from sqlalchemy.orm import Session
import hashlib
from passlib.context import CryptContext
router=APIRouter(tags=["Authentication"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post('/login')
def login(request:schemas.Login,db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == request.Username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if not user.password == hashlib.sha256(request.Password.encode()).hexdigest():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password")
    
    access_token = token.create_access_token(data={"sub": user.email})
    return {"message": "Login successful"}  