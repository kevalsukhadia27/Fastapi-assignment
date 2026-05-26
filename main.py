from fastapi import FastAPI, HTTPException
import firebase_admin
from firebase_admin import credentials, firestore

app = FastAPI(title="Internship CRUD API")

# Connect to your Firebase Database using your downloaded key file
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

COLLECTION_NAME = "users"

@app.get("/")
def home():
    return {"message": "Welcome to my FastAPI Internship App! Go to /docs to test it."}

# CREATE: Add a new item
@app.post("/items/")
def create_item(item_id: str, name: str, role: str):
    try:
        data = {"name": name, "role": role}
        db.collection(COLLECTION_NAME).document(item_id).set(data)
        return {"status": "Success", "message": f"Item {item_id} created."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# READ: Get an item by ID
@app.get("/items/{item_id}")
def read_item(item_id: str):
    doc = db.collection(COLLECTION_NAME).document(item_id).get()
    if doc.exists:
        return doc.to_dict()
    raise HTTPException(status_code=404, detail="Item not found")

# UPDATE: Edit an item
@app.put("/items/{item_id}")
def update_item(item_id: str, name: str, role: str):
    doc_ref = db.collection(COLLECTION_NAME).document(item_id)
    if not doc_ref.get().exists:
        raise HTTPException(status_code=404, detail="Item not found")
    doc_ref.update({"name": name, "role": role})
    return {"status": "Success"}

# DELETE: Remove an item
@app.delete("/items/{item_id}")
def delete_item(item_id: str):
    doc_ref = db.collection(COLLECTION_NAME).document(item_id)
    if not doc_ref.get().exists:
        raise HTTPException(status_code=404, detail="Item not found")
    doc_ref.delete()
    return {"status": "Success"}