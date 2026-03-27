from fastapi import APIRouter, HTTPException, status

from app.schemas.book import BookRequest, BookResponse
from app.services.book_service import book_service

router = APIRouter()


@router.post("/api/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookRequest):
    try:
        created_book = book_service.create_book(book.model_dump())
        return created_book
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while creating the book."
        )


@router.get("/api/books/{id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def get_book(id: str):
    try:
        book = book_service.get_book(id)

        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book with id '{0}' was not found.".format(id)
            )

        return book
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while retrieving the book."
        )
