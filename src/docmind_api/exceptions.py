"""Uygulamaya ozel hatalar."""


class DocMindError(Exception):
    """Tum uygulama hatalarinin atasi."""


class DocumentNotFoundError(DocMindError):
    """Istenen dokuman bulunamadi."""

    def __init__(self, document_id: int) -> None:
        self.document_id = document_id
        super().__init__(f"Dokuman bulunamadi: {document_id}")
