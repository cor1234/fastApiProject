from fastapi import APIRouter, Depends,status,Response,HTTPException
from typing import List
from sqlalchemy.orm import Session
from ..repository import blog
# from blog.database import SessionLocal

from .. import models, schemas,database
# from blog.main import get_db

router = APIRouter(prefix='/blog',tags=["Blogs"])

get_db=database.get_db

@router.get('/',response_model=List[schemas.ShowBlog])
def all(db: Session = Depends(get_db)):
    return blog.get_all(db)
    blogs = db.query(models.Blog).all()
    return blogs



@router.post('/',status_code=status.HTTP_201_CREATED)
def create(request: schemas.Blog,db: Session = Depends(get_db)):
    return blog.create(request,db)
    new_blog = models.Blog(title=request.title, body=request.body,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


 

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id:int,response: Response,db: Session = Depends(get_db)):
    return blog.destroy(id,response,db)
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"detail": "Blog not found"}
    db.delete(blog)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED)
def update(id:int,request: schemas.Blog,db: Session = Depends(get_db)):
    return blog.update(id,request,db)
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"detail": "Blog not found"}
    blog.title = request.title
    blog.body = request.body
    db.commit()
    return blog

# @app.get('/blog',response_model=List[schemas.ShowBlog],tags=["Blogs"])
# def all(db: Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs

@router.get('/{id}',status_code=200,response_model=schemas.ShowBlog)
def show(id:int,db: Session = Depends(get_db)):
    return blog.show(id,db)
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"detail": "Blog not found"}
    return blog