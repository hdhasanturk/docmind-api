import pytest

from docmind_api.chunking import chunk_text


def test_bos_metin_bos_liste_doner() -> None:
    assert chunk_text("") == []


def test_kisa_metin_tek_parca() -> None:
    assert chunk_text("merhaba", chunk_size=500) == ["merhaba"]


def test_parcalar_dogru_boyutta() -> None:
    result = chunk_text("a" * 1000, chunk_size=300, overlap=0)
    assert len(result) == 4
    assert all(len(c) <= 300 for c in result)


def test_overlap_calisiyor() -> None:
    result = chunk_text("0123456789", chunk_size=5, overlap=2)
    assert result[0] == "01234"
    assert result[1] == "34567"


def test_gecersiz_chunk_size() -> None:
    with pytest.raises(ValueError):
        chunk_text("test", chunk_size=0)


def test_overlap_cok_buyuk() -> None:
    with pytest.raises(ValueError):
        chunk_text("test", chunk_size=10, overlap=10)
