from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from mangum import Mangum

from app.config import settings
from app.routes.books import router as books_router

app = FastAPI(title="Books API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ALLOW_ORIGINS,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(books_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    missing_fields = []

    for error in exc.errors():
        error_type = error.get("type")
        error_location = error.get("loc", [])

        if error_type == "missing" and len(error_location) >= 2 and error_location[0] == "body":
            missing_fields.append(error_location[-1])

    if missing_fields:
        unique_fields = sorted(set(missing_fields))
        return JSONResponse(
            status_code=400,
            content={
                "detail": "Missing required field(s): {0}".format(", ".join(unique_fields))
            }
        )

    return JSONResponse(
        status_code=400,
        content={
            "detail": "Invalid request payload."
        }
    )


handler = Mangum(app)
