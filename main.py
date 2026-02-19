from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
app = FastAPI()


class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]

@app.get("/blog")
def index(limit = 10,published: bool = True, sort: Optional[str] = None):
    if published:
        return {"data": f"{limit} published blog list from db"}
    else:
        return {"data": f"{limit} blog list from db"}


@app.get("/blog/{id}")
def show(id: int):
    return {"data": id}

@app.get("/blog/unpublished")
def unpublished():
    return {"data": "unpublished blog"}

@app.get("/blog/{id}/comments")
def comments(id,limit=10):
    return {"data": {"1": "good", "2": "bad"}}

@app.post("/blog") 
def create_blog(blog: Blog):
    #return request
    return {"data": f"blog is created{blog.title}"}