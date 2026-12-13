"""Sentetik açısal hızdan kuaterniyon yönelimi hesaplayan kinematik model.

Koordinat sistemi ve dönüş yönü matematiksel örnek içindir. Aerodinamik,
motorlar, uçuş kontrolü ve gerçek araç sensörleri bu modüle dahil değildir.
"""

from math import cos, isfinite, sin, sqrt


def norm(q):
    """Dört bileşenli kuaterniyonun Öklid normu."""
    if len(q) != 4 or not all(isfinite(x) for x in q):
        raise ValueError("Dört sonlu kuaterniyon bileşeni gerekli.")
    return sqrt(sum(x * x for x in q))


def birim(q):
    """Kuaterniyonu normalize et; sıfır normu reddet."""
    uzunluk = norm(q)
    if uzunluk == 0:
        raise ValueError("Sıfır kuaterniyon yönelim belirtmez.")
    return tuple(x / uzunluk for x in q)


def carp(a, b):
    """Hamilton çarpımı. Bileşen sırası (w, x, y, z)."""
    w, x, y, z = a
    v, p, q, r = b
    return (
        w * v - x * p - y * q - z * r,
        w * p + x * v + y * r - z * q,
        w * q - x * r + y * v + z * p,
        w * r + x * q - y * p + z * v,
    )


def ilerlet(q, acisal_hiz, sure_s):
    """Sabit gövde açısal hızı (rad/s) ile bir zaman adımı ilerle.

    Bu fonksiyon açısal hızı üretmez ve motora çıkış vermez. Girdi, önceden
    belirlenmiş sentetik bir ölçüm dizisinden gelmelidir.
    """
    if len(acisal_hiz) != 3 or not all(isfinite(x) for x in acisal_hiz):
        raise ValueError("Üç sonlu açısal hız bileşeni gerekli.")
    if not isfinite(sure_s) or sure_s <= 0:
        raise ValueError("Zaman adımı pozitif ve sonlu olmalı.")
    q = birim(q)
    hiz = sqrt(sum(x * x for x in acisal_hiz))
    if hiz == 0:
        return q
    yari_aci = hiz * sure_s / 2
    olcek = sin(yari_aci) / hiz
    donus = (cos(yari_aci), *(x * olcek for x in acisal_hiz))
    return birim(carp(q, donus))


def vektor_dondur(q, v):
    """Gövde vektörünü kuaterniyonla referans eksenlerine döndür."""
    if len(v) != 3 or not all(isfinite(x) for x in v):
        raise ValueError("Üç sonlu vektör bileşeni gerekli.")
    q = birim(q)
    t = carp(carp(q, (0.0, *v)), (q[0], -q[1], -q[2], -q[3]))
    return t[1:]
