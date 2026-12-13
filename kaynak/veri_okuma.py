"""CSV biçimindeki çevresel laboratuvar ölçümlerini okur."""
import csv
from pathlib import Path

ALANLAR = ("sicaklik_c", "nem_yuzde")


def oku(yol):
    with Path(yol).open(encoding="utf-8-sig", newline="") as dosya:
        okuyucu = csv.DictReader(dosya)
        baslik = okuyucu.fieldnames or []
        if len(baslik) != len(set(baslik)) or set(baslik) != set(ALANLAR):
            raise ValueError("CSV sütunları: sicaklik_c,nem_yuzde")
        satirlar = list(okuyucu)
    if not satirlar:
        raise ValueError("Ölçüm bulunamadı.")
    return satirlar
