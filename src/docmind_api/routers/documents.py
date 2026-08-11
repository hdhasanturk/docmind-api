"""Dokuman endpoint'leri."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from docmind_api import service
from docmind_api.database import get_db
from docmind_api.models import Chunk, Document
from docmind_api.schemas import ChunkRead, DocumentCreate, DocumentRead

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("", response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
def create_document(
    payload: DocumentCreate,
    db: Session = Depends(get_db),
) -> Document:
    """Yeni dokuman olusturur."""
    return service.create_document(db, payload)


@router.get("", response_model=list[DocumentRead])
def list_documents(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
) -> list[Document]:
    """Dokumanlari listeler."""
    return service.list_documents(db, skip, limit)


@router.get("/{document_id}", response_model=DocumentRead)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
) -> Document:
    """Tek dokuman getirir."""
    return service.get_document(db, document_id)


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
) -> None:
    """Dokumani siler."""
    service.delete_document(db, document_id)


@router.post(
    "/{document_id}/chunks",
    response_model=list[ChunkRead],
    status_code=status.HTTP_201_CREATED,
)
def chunk_document(
    document_id: int,
    db: Session = Depends(get_db),
) -> list[Chunk]:
    """Dokumani parcalara boler ve kaydeder."""
    return service.chunk_document(db, document_id)


@router.get("/{document_id}/chunks", response_model=list[ChunkRead])
def list_chunks(
    document_id: int,
    db: Session = Depends(get_db),
) -> list[Chunk]:
    """Bir dokumanin parcalarini listeler."""
    return service.list_chunks(db, document_id)
