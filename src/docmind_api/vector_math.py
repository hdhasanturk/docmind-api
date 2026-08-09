"""Vektör matamatigi"""

import math


def dot(a: list[float], b: list[float]) -> float:
    """iki vektörün iç çarpımını hesaplar.(dot product)
    formul:a1*b1+a2*b2+.....an*bn"""
    if len(a) != len(b):
        raise ValueError("İki vektörün boyutları eşit olmalıdır.")
    return sum(x * y for x, y in zip(a, b, strict=True))


def norm(v: list[float]) -> float:
    """Bir vektörün normunu hesaplar. (L 2 norm)
    formul: sqrt(a1^2+a2^2+...n^2)"""
    return math.sqrt(sum(x * x for x in v))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """iki vektorün kosinüs benzerliğini hesaplar.

    formul: dot(a,b)/(norm(a)*norm(b))
    sonuc -1 ile 1 arasındadir .

    """

    norm_a = norm(a)
    norm_b = norm(b)
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Norm sıfır olamaz. sifir vektörün yonu yok benzerlik olmaz ")
    return dot(a, b) / (norm_a * norm_b)
