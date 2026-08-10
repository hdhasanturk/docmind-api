"""FastAPI uygulamasi."""

from fastapi import FastAPI

from docmind_api.config import settings
from docmind_api.database import Base, engine
from docmind_api.routers import documents, health

Base.metadata.create_all(bind=engine)
app = FastAPI(
    title=settings.app_name,
    description="Belge deposu ve parçalama servisi",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(documents.router)
