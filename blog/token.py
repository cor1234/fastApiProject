from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
SECRET_KEY='9f1c4a7d8b3e5c2f6a9d0e1b4c3f7a8d9e2b6c4f1a3e5d7c9b0a8f6d4c2b1e3'
ALGORITHM='HS256'
ACCESS_TOKEN_EXPIRE_MINUTES=30


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    # use a numeric (unix) timestamp for the `exp` claim to ensure compatibility
    to_encode.update({"exp": int(expire.timestamp())})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt