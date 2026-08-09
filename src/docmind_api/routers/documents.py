"""Dokumanlar ile ilgili endpoint'ler."""

from datetime import datetime
from typing import Any

from fastapi import APIRouter, HTTPException, status

from docmind_api.schemas import DocumentCreate, DocumentRead

router = APIRouter(prefix="/documents", tags=["documents"])
_db: dict[int, dict[str, Any]] = {}
_next_id: int = 1


@router.post("", response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
def create_document(payload: DocumentCreate) -> DocumentRead:
    """Yeni dokuman olusturur."""
    global _next_id
    kayit: dict[str, Any] = {
        "id": _next_id,
        "title": payload.title,
        "content": payload.content,
        "created_at": datetime.now(),
    }
    _db[_next_id] = kayit
    _next_id += 1
    return DocumentRead.model_validate(kayit)


@router.get("", response_model=list[DocumentRead])
def list_documents(skip: int = 0, limit: int = 10) -> list[DocumentRead]:
    """Tum dokumanlari listeler."""
    kayitlar = list(_db.values())[skip : skip + limit]
    return [DocumentRead.model_validate(k) for k in kayitlar]


@router.get("/{document_id}", response_model=DocumentRead)
def get_document(document_id: int) -> DocumentRead:
    """Tek bir dokuman getirir."""
    if document_id not in _db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dokuman bulunamadi")
    return DocumentRead.model_validate(_db[document_id])


@router.delete("/{doc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(document_id: int) -> None:
    """dokuman siler."""
    if document_id not in _db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dokuman bulunamadi")
    del _db[document_id]
