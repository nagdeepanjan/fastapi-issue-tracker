from fastapi import FastAPI

app = FastAPI()

items=[{"id":1, "name":"One"},{"id":2, "name":"Two"}, {"id":3, "name":"Three"}]

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/items")
def get_items():
    return {"items": items}