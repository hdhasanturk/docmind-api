"""Pytest Ortak fixture'lari"""

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from docmind_api.database import Base, get_db
from docmind_api.main import app


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    """Her test için temiz bellek ici veritabani ."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    test_session_maker = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = test_session_maker()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(db_session: Session) -> Generator[TestClient, None, None]:
    """get_db'yi test veritabaniyla degistirilmis TestClient."""

    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
