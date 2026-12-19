from fastapi import FastAPI, HTTPException

app = FastAPI()

items=[{"id":1, "name":"One"},{"id":2, "name":"Two"}, {"id":3, "name":"Three"}]

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/items")
def get_items():
    return {"items": items}

@app.get("/items/{item_id}")
def get_item(item_id:int):
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

