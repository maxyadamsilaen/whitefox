from tests.conftest import client


def test_create_and_get_book_integration():
    payload = {
        "id": "/books/id100",
        "author": "/authors/id100",
        "name": "Integration Testing with FastAPI",
        "note": "Integration test example.",
        "serial": "C040200"
    }

    create_response = client.post("/api/books", json=payload)
    assert create_response.status_code == 201
    assert create_response.json() == payload

    get_response = client.get("/api/books/id100")
    assert get_response.status_code == 200
    assert get_response.json() == payload