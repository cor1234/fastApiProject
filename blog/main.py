import hashlib
from typing import List
from fastapi import FastAPI, Depends,status,Response,HTTPException
from . import schemas, models
from .database import engine, SessionLocal,get_db
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from .router import blog,user,authentication
from blog import database
app=FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(blog.router)
app.include_router(user.router)
app.include_router(authentication.router)
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
# @app.post('/blog',status_code=status.HTTP_201_CREATED,tags=["Blogs"])
# def create(request: schemas.Blog,db: Session = Depends(get_db)):
#     new_blog = models.Blog(title=request.title, body=request.body,user_id=1)
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog


# @app.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT,tags=["Blogs"])
# def destroy(id,response: Response,db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {"detail": "Blog not found"}
#     db.delete(blog)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

# @app.put('/blog/{id}',status_code=status.HTTP_202_ACCEPTED,tags=["Blogs"])
# def update(id,request: schemas.Blog,db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {"detail": "Blog not found"}
#     blog.title = request.title
#     blog.body = request.body
#     db.commit()
#     return blog

# # @app.get('/blog',response_model=List[schemas.ShowBlog],tags=["Blogs"])
# # def all(db: Session = Depends(get_db)):
# #     blogs = db.query(models.Blog).all()
# #     return blogs

# @app.get('/blog/{id}',status_code=200,response_model=schemas.ShowBlog,tags=["Blogs"])
# def show(id,response: Response,db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {"detail": "Blog not found"}
#     return blog

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# def hash_password(password: str) -> str:
#     sha256 = hashlib.sha256(password.encode()).hexdigest()
#     return pwd_context.hash(sha256)
# @app.post('/user',response_model=schemas.ShowUser,tags=["Users"],status_code=status.HTTP_201_CREATED)
# def create_user(request: schemas.User,db: Session = Depends(get_db)):
#     hashed_password = pwd_context.hash(request.password)
#     hashed_password = hash_password(request.password)
#     new_user = models.User(name=request.name, email=request.email, password=hashed_password)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user


# @app.get('/user/{id}',response_model=schemas.ShowUser,tags=["Users"],status_code=status.HTTP_200_OK)
# def get_user(id: int, db: Session=Depends(get_db)):
#     user= db.query(models.User).filter(models.User.id == id).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
#     return user