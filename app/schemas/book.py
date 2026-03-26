from pydantic import BaseModel


class BookRequest(BaseModel):
    id: str
    author: str
    name: str
    note: str
    serial: str


class BookResponse(BaseModel):
    id: str
    author: str
    name: str
    note: str
    serial: str