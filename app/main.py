from fastapi import FastAPI

from app.routes.books import router as books_router

app = FastAPI(title="Books API")

app.include_router(books_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}