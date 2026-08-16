"""Is mantıgı katamni"""

import logging

from sqlalchemy.orm import Session

from docmind_api import repository
from docmind_api.chunking import chunk_text
from docmind_api.config import settings
from docmind_api.exceptions import DocumentNotFoundError
from docmind_api.models import Chunk, Document
from docmind_api.schemas import DocumentCreate

logger = logging.getLogger(__name__)


def create_document(db: Session, payload: DocumentCreate) -> Document:
    """Yeni dokuman olusturur"""
    return repository.create_document(db, payload.title, payload.content)


def list_documents(db: Session, skip: int, limit: int) -> list[Document]:
    """Dokumanları listeler"""
    return repository.list_documents(db, skip, limit)


def get_document(db: Session, document_id: int) -> Document:
    """Dokuman getirir, yoksa hata fırlatır"""
    doc = repository.get_document(db, document_id)
    if doc is None:
        raise DocumentNotFoundError(document_id)
    return doc


def delete_document(db: Session, document_id: int) -> None:
    """Dokumani siler ."""
    doc = get_document(db, document_id)
    repository.delete_document(db, doc)


def chunk_document(db: Session, document_id: int) -> list[Chunk]:
    """Dokumani parcalara boler ve kayt eder."""
    """ Önceki paraçlar silinir ve böylece terar cagrilimca kopya olusmaz"""
    doc = get_document(db, document_id)
    logger.info("Parçalama başlıyyor:doc_id=%s, uzunluk=%s", document_id, len(doc.content))

    repository.delete_chunks(db, document_id)

    parcalar = chunk_text(
        doc.content,
        chunk_size=settings.default_chunk_size,
        overlap=settings.default_overlap,
    )

    logger.info("parçalama bitti:doc_id=%s,parca_sayisi=%s", document_id, len(parcalar))
    return repository.create_chunks(db, document_id, parcalar)


def list_chunks(db: Session, document_id: int) -> list[Chunk]:
    """Bir dokuamnın parcalarını listeler"""
    get_document(db, document_id)
    return repository.list_chunks(db, document_id)
