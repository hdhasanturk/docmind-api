"""Dokuman EndPoint testi."""

from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_dokuman_olustur(client: TestClient) -> None:
    r = client.post("/documents", json={"title": "Test", "content": "icerik"})
    assert r.status_code == 201

    veri = r.json()
    assert veri["title"] == "Test"
    assert "id" in veri
    assert "created_at" in veri


def test_bos_baslik_reddedilir(client: TestClient) -> None:
    r = client.post("/documents", json={"title": "", "Content": "icerik"})
    assert r.status_code == 422


def test_fazladan_alan_reddedilir(client: TestClient) -> None:
    r = client.post(
        "/documents",
        json={"title": "Test", "content": "icerik", "id": 999},
    )
    assert r.status_code == 422


def test_dokuman_listele(client: TestClient) -> None:
    client.post("/documents", json={"title": "Bir", "content": "a"})
    client.post("/documents", json={"title": "Ikır", "content": "b"})

    r = client.get("/documents")
    assert r.status_code == 200
    assert len(r.json()) == 2


def test_tek_dokuman_getir(client: TestClient) -> None:
    olustur = client.post("/documents", json={"title": "Test", "content": "icerik"})
    doc_id = olustur.json()["id"]

    r = client.get(f"/documents/{doc_id}")
    assert r.status_code == 200
    assert r.json()["title"] == "Test"


def test_olmayan_dokuman_404(client: TestClient) -> None:
    r = client.get("/documents/999")
    assert r.status_code == 404


def test_dokuman_sil(client: TestClient) -> None:
    olustur = client.post("/documents", json={"title": "Test", "content": "icerik"})
    doc_id = olustur.json()["id"]

    r = client.delete(f"/documents/{doc_id}")
    assert r.status_code == 204

    kontrol = client.get(f"/documents/{doc_id}")
    assert kontrol.status_code == 404


def test_olmayan_dokumani_silme_404(client: TestClient) -> None:
    r = client.delete("/documents/999")
    assert r.status_code == 404
