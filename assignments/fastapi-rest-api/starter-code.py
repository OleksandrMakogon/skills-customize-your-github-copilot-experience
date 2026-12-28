# Starter code for the FastAPI REST API assignment

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None


items: dict[int, Item] = {}


@app.get("/")
def read_root():
    # TODO: Return a welcome message.
    pass


@app.get("/items/{item_id}")
def read_item(item_id: int):
    # TODO: Return the item or raise a 404 HTTPException.
    pass


@app.post("/items")
def create_item(item: Item):
    # TODO: Store the item and return it with a generated integer ID.
    pass


@app.get("/items")
def list_items():
    # TODO: Return all stored items.
    pass
