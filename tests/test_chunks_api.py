"""Chunk endpoint testleri"""

from fastapi.testclient import TestClient

UZUN_METIN = UZUN_METIN = "Yapay zeka muhendisligi zor ama ogrenilebilir. " * 30


def _dokuman_olustur(client: TestClient, content: str = UZUN_METIN) -> int:
    r = client.post("/documents", json={"title": "Test", "content": content})
    return int(r.json()["id"])


def test_parcalama(client: TestClient) -> None:
    doc_id = _dokuman_olustur(client)

    r = client.post(f"/documents/{doc_id}/chunks")
    assert r.status_code == 201

    parcalar = r.json()
    assert len(parcalar) > 1
    assert parcalar[0]["index"] == 0
    assert parcalar[0]["document_id"] == doc_id


def test_parcalar_sirali(client: TestClient) -> None:
    doc_id = _dokuman_olustur(client)
    client.post(f"/documents/{doc_id}/chunks")
    r = client.get(f"/documents/{doc_id}/chunks")
    parcalar = r.json()
    indexler = [p["index"] for p in parcalar]
    assert indexler == sorted(indexler)


def test_tekrar_parcalama_kopyalama_olusturmaz(client: TestClient) -> None:
    """Aynı dokumanı iki kez parcalamyınca para sayisi degişmelidir"""
    doc_id = _dokuman_olustur(client)
    ilk = client.post(f"/documents/{doc_id}/chunks").json()
    ikinci = client.post(f"/documents/{doc_id}/chunks").json()

    assert len(ilk) == len(ikinci)

    liste = client.get(f"/documents/{doc_id}/chunks").json()
    assert len(liste) == len(ilk)


def test_olmayan_dokumani_parcalama_404(client: TestClient) -> None:
    r = client.post("/documents/999/chunks")
    assert r.status_code == 404


def test_olmayan_dokumanin_parcalari_404(client: TestClient) -> None:
    r = client.get("/documents/999/chunks")
    assert r.status_code == 404


def test_dokuman_silinince_parcalar_da_silinir(client: TestClient) -> None:
    """Cascade testi."""
    doc_id = _dokuman_olustur(client)
    client.post(f"/documents/{doc_id}/chunks")

    client.delete(f"/documents/{doc_id}")

    r = client.get(f"/documents/{doc_id}/chunks")
    assert r.status_code == 404
