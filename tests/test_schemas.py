import pytest
from pydantic import ValidationError

from docmind_api.schemas import DocumentCreate


def test_gecerli_dokuman() -> None:
    d = DocumentCreate(title="Test", content="icerik")
    assert d.title == "Test"


def test_bos_baslik_reddedilir() -> None:
    with pytest.raises(ValidationError):
        DocumentCreate(title="", content="icerik")


def test_sadece_bosluk_baslik_reddedilir() -> None:
    with pytest.raises(ValidationError):
        DocumentCreate(title="   ", content="icerik")


def test_baslik_bosluklari_temizlenir() -> None:
    d = DocumentCreate(title="  Test  ", content="icerik")
    assert d.title == "Test"


def test_cok_uzun_baslik_reddedilir() -> None:
    with pytest.raises(ValidationError):
        DocumentCreate(title="a" * 201, content="icerik")


def test_bos_icerik_reddedilir() -> None:
    with pytest.raises(ValidationError):
        DocumentCreate(title="Test", content="")


def test_id_gonderilemez() -> None:
    with pytest.raises(ValidationError):
        DocumentCreate(title="Test", content="icerik", id=999)  # type: ignore[call-arg]
