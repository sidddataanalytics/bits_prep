from fastapi.testclient import TestClient
from main import app

# TestClient sends requests straight to the app; no server needs to be running
client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}


def test_read_existing_item():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "pen", "price": 2.5}


def test_read_missing_item_returns_404():
    response = client.get("/items/99")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}


def test_update_item():
    response = client.put("/items/5", json={"name": "pencil", "price": 1.0})
    assert response.status_code == 200
    assert response.json() == {"item_name": "pencil", "item_id": 5}


def test_create_item():
    # tags is sent but should NOT come back, because ItemOut has no tags field
    response = client.post("/items", json={"name": "book", "price": 10, "tags": ["paper"]})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "name": "book", "price": 10.0}


def test_create_item_rejects_empty_name():
    # Field(min_length=1) should reject an empty name with 422
    response = client.post("/items", json={"name": "", "price": 10})
    assert response.status_code == 422


def test_create_item_rejects_zero_price():
    # Field(gt=0) should reject price 0 with 422
    response = client.post("/items", json={"name": "book", "price": 0})
    assert response.status_code == 422