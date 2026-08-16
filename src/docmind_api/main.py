"""FastAPI uygulamasi."""

import logging
import time
from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse

from docmind_api.config import settings
from docmind_api.database import Base, engine
from docmind_api.exceptions import DocumentNotFoundError
from docmind_api.logging_config import setup_logging
from docmind_api.models import Chunk, Document  # noqa: F401
from docmind_api.routers import documents, health

setup_logging(debug=settings.debug)

logger = logging.getLogger(__name__)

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
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.middleware("http")
async def log_requests(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    """Her istegi ve suresini loglar."""
    baslangic = time.perf_counter()
    response = await call_next(request)
    sure_ms = (time.perf_counter() - baslangic) * 1000

    logger.info(
        "%s %s -> %s (%.1fms)",
        request.method,
        request.url.path,
        response.status_code,
        sure_ms,
    )
    return response


app.include_router(health.router)
app.include_router(documents.router)
