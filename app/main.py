from fastapi import FastAPI

from . import store
from .models import Expense

# build variant 1
app = FastAPI(title="Expense service", version="0.1.1")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/expenses")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/expenses")
def create(item: Expense):
    store.add(item.name)
    return item
