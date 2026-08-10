"""Dokuman endpoint'leri."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from docmind_api.database import get_db
from docmind_api.models import Document
from docmind_api.schemas import DocumentCreate, DocumentRead

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("", response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
def create_document(
    payload: DocumentCreate,
    db: Session = Depends(get_db),
) -> Document:
    """Yeni dokuman olusturur."""
    doc = Document(title=payload.title, content=payload.content)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


@router.get("", response_model=list[DocumentRead])
def list_documents(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
) -> list[Document]:
    """Dokumanlari listeler."""
    stmt = select(Document).offset(skip).limit(limit)
    return list(db.scalars(stmt).all())


@router.get("/{document_id}", response_model=DocumentRead)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
) -> Document:
    """Tek dokuman getirir."""
    doc = db.get(Document, document_id)
    if doc is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dokuman bulunamadi: {document_id}",
        )
    return doc


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
) -> None:
    """Dokuman siler."""
    doc = db.get(Document, document_id)
    if doc is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dokuman bulunamadi: {document_id}",
        )
    db.delete(doc)
    db.commit()