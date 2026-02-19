from fastapi import APIRouter
from models.note import Note
from config.db import conn
from schemas.note import noteEntity, notesEntity
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
note=APIRouter()

# note.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")
@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs=conn.notes.notes.find({})
    newDocs=[]
    for doc in docs:
        print(doc)
        newDocs.append({
            "id":doc["_id"],
            # "notes":doc.get('"notes"', "No note available"),
            "title":doc['title'],
            #"title": doc.get("title", "No title available"),
            "desc":doc["desc"],
            "important":doc["important"]
        })
    return templates.TemplateResponse(
        request=request, name="index.html", context={"request": request, "newDocs": newDocs}
    )
 


# @note.post("/")
# def add_note(note:Note):
#     inserted_note=conn.notes.notes.insert_one(dict(note))
#     return noteEntity(inserted_note)


@note.post("/")
async def create_item(request:Request):
    form=await request.form()
    formDict=dict(form)
    formDict["important"] = True if formDict["important"]=="on" else False
    note=conn.notes.notes.insert_one(formDict)
    return {"Success":True}


