from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Connect to MongoDB Atlas
try:
    conn = MongoClient(
        "mongodb+srv://manjeshydv:manjesh123@cluster0.flt2skd.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    )
    conn.admin.command("ping")  # test connection
    print("✅ MongoDB connection successful!")
    # Use "notes" database and default collection "notes"
    db = conn.notes
    collection = db.notes  # collection is now "notes"
except ConnectionFailure as e:
    print("❌ MongoDB connection failed:", e)

# Insert a test note
@app.get("/insert-test")
async def insert_test():
    test_data = {"note": "This is a test note"}
    result = collection.insert_one(test_data)
    return {"inserted_id": str(result.inserted_id)}

# Fetch all notes and display
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    docs = conn.notes.notes.find({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "id": str(doc["_id"]),
            "note": doc.get("note")
        })
    return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})
# Example endpoint
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}
