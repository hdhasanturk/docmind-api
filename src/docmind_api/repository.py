"""Veritabani erisim katmani."""

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from docmind_api.models import Chunk, Document


def create_document(db: Session, title: str, content: str) -> Document:
    """Yeni dokuman kaydeder."""
    doc = Document(title=title, content=content)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


def get_document(db: Session, document_id: int) -> Document | None:
    """Dokuman getirir, yoksa None doner."""
    return db.get(Document, document_id)


def list_documents(db: Session, skip: int = 0, limit: int = 10) -> list[Document]:
    """Dokumanlari sayfali listeler."""
    stmt = select(Document).offset(skip).limit(limit)
    return list(db.scalars(stmt).all())


def delete_document(db: Session, doc: Document) -> None:
    """Dokumani siler."""
    db.delete(doc)
    db.commit()


def delete_chunks(db: Session, document_id: int) -> None:
    """Bir dokumanin tum parcalarini siler."""
    stmt = delete(Chunk).where(Chunk.document_id == document_id)
    db.execute(stmt)
    db.commit()


def create_chunks(db: Session, document_id: int, texts: list[str]) -> list[Chunk]:
    """Parcalari toplu kaydeder."""
    chunks = [Chunk(document_id=document_id, index=i, text=t) for i, t in enumerate(texts)]
    db.add_all(chunks)
    db.commit()
    return chunks


def list_chunks(db: Session, document_id: int) -> list[Chunk]:
    """Bir dokumanin parcalarini sirali listeler."""
    stmt = select(Chunk).where(Chunk.document_id == document_id).order_by(Chunk.index)
    return list(db.scalars(stmt).all())
