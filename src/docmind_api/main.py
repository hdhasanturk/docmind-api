"""FastAPI uygulamasi."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from docmind_api.config import settings
from docmind_api.database import Base, engine
from docmind_api.exceptions import DocumentNotFoundError
from docmind_api.models import Chunk, Document  # noqa: F401
from docmind_api.routers import documents, health

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="Belge deposu ve parcalama servisi",
    version="0.1.0",
)


@app.exception_handler(DocumentNotFoundError)
def handle_document_not_found(
    request: Request,
    exc: DocumentNotFoundError,
) -> JSONResponse:
    """DocumentNotFoundError'i 404 yanitina cevirir."""
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


app.include_router(health.router)
app.include_router(documents.router)
