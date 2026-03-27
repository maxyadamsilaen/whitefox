from app.services.book_service import book_service


def test_create_book_success(client, monkeypatch):
    payload = {
        "id": "/books/id1",
        "author": "/authors/id1",
        "name": "Fancy Tech",
        "note": "Awesome book for beginners in Fancy.",
        "serial": "C040102"
    }

    monkeypatch.setattr(book_service, "create_book", lambda book_data: book_data)

    response = client.post("/api/books", json=payload)

    assert response.status_code == 201
    assert response.json() == payload


def test_create_book_missing_fields_returns_400(client):
    payload = {
        "id": "/books/id2",
        "author": "/authors/id2",
        "name": "Fancy Tech 2"
    }

    response = client.post("/api/books", json=payload)

    assert response.status_code == 400
    assert "Missing required field(s)" in response.json()["detail"]


def test_create_book_server_error_returns_500(client, monkeypatch):
    payload = {
        "id": "/books/id5",
        "author": "/authors/id5",
        "name": "Fancy Tech 5",
        "note": "Fifth Fancy book.",
        "serial": "C040105"
    }

    def raise_error(_book_data):
        raise RuntimeError("write failed")

    monkeypatch.setattr(book_service, "create_book", raise_error)

    response = client.post("/api/books", json=payload)

    assert response.status_code == 500
    assert "unexpected error" in response.json()["detail"].lower()


def test_get_book_success(client, monkeypatch):
    payload = {
        "id": "/books/id3",
        "author": "/authors/id3",
        "name": "Fancy Tech 3",
        "note": "Third Fancy book.",
        "serial": "C040103"
    }

    monkeypatch.setattr(book_service, "get_book", lambda short_id: payload)

    response = client.get("/api/books/id3")

    assert response.status_code == 200
    assert response.json() == payload


def test_get_book_not_found_returns_404(client, monkeypatch):
    monkeypatch.setattr(book_service, "get_book", lambda short_id: None)

    response = client.get("/api/books/id999")

    assert response.status_code == 404
    assert "was not found" in response.json()["detail"]


def test_get_book_server_error_returns_500(client, monkeypatch):
    def raise_error(_short_id):
        raise RuntimeError("read failed")

    monkeypatch.setattr(book_service, "get_book", raise_error)

    response = client.get("/api/books/id500")

    assert response.status_code == 500
    assert "unexpected error" in response.json()["detail"].lower()
