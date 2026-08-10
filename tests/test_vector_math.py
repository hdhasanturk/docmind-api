import pytest

from docmind_api.vector_math import cosine_similarity, dot, norm


def test_dot_temel() -> None:
    assert dot([3, 4], [4, 3]) == 24


def test_dot_dik_vektorler_sifir() -> None:
    assert dot([1, 0], [0, 1]) == 0


def test_dot_ters_yon_negatif() -> None:
    assert dot([3, 4], [-3, -4]) == -25


def test_dot_farkli_boyut_hata() -> None:
    with pytest.raises(ValueError):
        dot([1, 2], [1, 2, 3])


def test_norm_pisagor() -> None:
    assert norm([3, 4]) == 5.0


def test_norm_birim_vektor() -> None:
    assert norm([1, 0]) == 1.0


def test_norm_sifir_vektor() -> None:
    assert norm([0, 0]) == 0.0


def test_cosine_ayni_yon() -> None:
    assert cosine_similarity([1, 1], [2, 2]) == pytest.approx(1.0)


def test_cosine_benzer_yon() -> None:
    assert cosine_similarity([3, 4], [4, 3]) == pytest.approx(0.96)


def test_cosine_dik() -> None:
    assert cosine_similarity([1, 0], [0, 1]) == pytest.approx(0.0)


def test_cosine_ters() -> None:
    assert cosine_similarity([1, 0], [-1, 0]) == pytest.approx(-1.0)


def test_cosine_sifir_vektor_hata() -> None:
    with pytest.raises(ValueError):
        cosine_similarity([0, 0], [1, 1])


def test_cosine_uzunluktan_bagimsiz() -> None:
    """ayni yöndeki farkli uzunluktaki vektörlerin kosinüs benzerliği 1 olmalı"""
    kisa = cosine_similarity([1, 1], [1, 0])
    uzun = cosine_similarity([100, 100], [50, 0])
    assert kisa == pytest.approx(uzun)
