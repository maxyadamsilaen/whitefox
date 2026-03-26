from tests.conftest import client


def test_create_book_success():
    payload = {
        "id": "/books/id1",
        "author": "/authors/id1",
        "name": "Fancy Tech",
        "note": "Awesome book for beginners in Fancy.",
        "serial": "C040102"
    }

    response = client.post("/api/books", json=payload)

    assert response.status_code == 201
    assert response.json() == payload


def test_create_book_missing_fields_returns_400():
    payload = {
        "id": "/books/id2",
        "author": "/authors/id2",
        "name": "Fancy Tech 2"
    }

    response = client.post("/api/books", json=payload)

    assert response.status_code == 400
    assert "Missing required field(s)" in response.json()["detail"]


def test_get_book_success():
    payload = {
        "id": "/books/id3",
        "author": "/authors/id3",
        "name": "Fancy Tech 3",
        "note": "Third Fancy book.",
        "serial": "C040103"
    }

    create_response = client.post("/api/books", json=payload)
    assert create_response.status_code == 201

    response = client.get("/api/books/id3")

    assert response.status_code == 200
    assert response.json() == payload


def test_get_book_not_found_returns_404():
    response = client.get("/api/books/id999")

    assert response.status_code == 404
    assert "was not found" in response.json()["detail"]