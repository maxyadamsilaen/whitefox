import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.repositories.book_repository import book_repository


class FakeDynamoTable(object):
    def __init__(self):
        self._items = {}

    def put_item(self, Item):
        self._items[Item["id"]] = dict(Item)
        return {"ResponseMetadata": {"HTTPStatusCode": 200}}

    def get_item(self, Key):
        item = self._items.get(Key["id"])
        if item is None:
            return {}
        return {"Item": dict(item)}


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def fake_dynamo_table(monkeypatch):
    table = FakeDynamoTable()
    monkeypatch.setattr(book_repository, "_table", table, raising=False)
    monkeypatch.setattr(book_repository, "_get_table", lambda: table)
    return table
