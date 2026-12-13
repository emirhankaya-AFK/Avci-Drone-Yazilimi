"""JSON ve CSV biçiminde özet rapor üretir."""
import csv
import json
from pathlib import Path


def yaz(ozet, klasor):
    klasor = Path(klasor)
    klasor.mkdir(parents=True, exist_ok=True)
    json_yolu = klasor / "ozet.json"
    csv_yolu = klasor / "ozet.csv"
    if json_yolu.exists() or csv_yolu.exists():
        raise FileExistsError("Rapor zaten var; yeni bir çıktı klasörü seçin.")
    with json_yolu.open("x", encoding="utf-8") as dosya:
        json.dump(ozet, dosya, ensure_ascii=False, indent=2, allow_nan=False)
    with csv_yolu.open("x", encoding="utf-8-sig", newline="") as dosya:
        yazar = csv.DictWriter(dosya, fieldnames=["alan", "adet", "ortalama", "medyan", "minimum", "maksimum", "standart_sapma"])
        yazar.writeheader()
        for alan, deger in ozet.items():
            yazar.writerow({"alan": alan, **deger})
    return json_yolu, csv_yolu
