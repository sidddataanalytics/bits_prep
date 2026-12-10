# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Fake in-memory "database": item id -> item data
DB = {1: {"id": 1, "name": "pen", "price": 2.5}}


# Data the client sends when creating an item (validated by Field rules)
class ItemIn(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    tags: list[str] = []


# Data the API sends back (extra fields like tags are dropped)
class ItemOut(BaseModel):
    id: int
    name: str
    price: float


# Data the client sends when updating an item
class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}", response_model=ItemOut)
def read_item(item_id: int):
    # Return 404 if the id is not in our fake database
    if item_id not in DB:
        raise HTTPException(status_code=404, detail="Item not found")
    return DB[item_id]


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}


@app.post("/items", response_model=ItemOut, status_code=201)
def create_item(item: ItemIn):
    return {"id": 1, **item.model_dump()}
