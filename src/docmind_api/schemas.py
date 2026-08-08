"""API istek ve yanit modelleri."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class DocumentCreate(BaseModel):
    """Yeni dokuman olusturma istegi (kullanicidan gelir)."""

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=200, description="Dokuman basligi")
    content: str = Field(min_length=1, description="Dokuman icerigi")

    @field_validator("title")
    @classmethod
    def baslik_bosluk_olmamali(cls, v: str) -> str:
        temiz = v.strip()
        if not temiz:
            raise ValueError("Baslik sadece bosluk olamaz")
        return temiz


class DocumentRead(BaseModel):
    """Dokuman yaniti (kullaniciya gider)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    created_at: datetime


class ChunkRead(BaseModel):
    """Parca yaniti."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    document_id: int
    index: int
    text: str
