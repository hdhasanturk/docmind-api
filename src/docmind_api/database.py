"""Veritabani baglantisi ve session yonetimi."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

DATABASE_URL = "sqlite:///./docmind.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Tum modellerin turedigi temel sinif."""


def get_db() -> Generator[Session, None, None]:
    """Her istek icin bir session acar, is bitince kapatir."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
