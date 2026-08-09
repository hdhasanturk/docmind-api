"""Sağlık kontrolü endpoint'i"""

from fastapi import APIRouter

router = APIRouter(tags=["health "])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Sağlık kontrolü endpoint'i."""
    return {"status": "ok"}
