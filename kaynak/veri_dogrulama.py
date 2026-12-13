"""Çevresel ölçümlerin sayısal geçerliliğini denetler."""
import math
from .veri_okuma import ALANLAR


def dogrula(satirlar):
    sonuc = {alan: [] for alan in ALANLAR}
    for no, satir in enumerate(satirlar, 2):
        if set(satir) != set(ALANLAR):
            raise ValueError(f"Satır {no}: sütun sayısı hatalı.")
        for alan in ALANLAR:
            try:
                deger = float(satir[alan])
                if not math.isfinite(deger):
                    raise ValueError()
                if alan == "nem_yuzde" and not 0 <= deger <= 100:
                    raise ValueError()
                if alan == "sicaklik_c" and not -273.15 <= deger <= 1000:
                    raise ValueError()
            except (ValueError, TypeError):
                raise ValueError(f"Satır {no}: geçersiz {alan}") from None
            sonuc[alan].append(deger)
    if not sonuc[ALANLAR[0]]:
        raise ValueError("Veri boş.")
    return sonuc
