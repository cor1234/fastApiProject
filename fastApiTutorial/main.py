from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")
# @app.get("/")
# def read_root():
#     return {"Hello": "World"}
conn = MongoClient("mongodb+srv://rohan2019rk_db_user:Rohandbg%402022@fastapicluster.858idoo.mongodb.net/")

@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs=conn.notes.notes.find({})
    newDocs=[]
    for doc in docs:
        print(doc)
        newDocs.append({
            "id":doc["_id"],
            "notes":doc.get('"notes"', "No note available")
        })
    return templates.TemplateResponse(
        request=request, name="index.html", context={"request": request, "newDocs": newDocs}
    )

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}