"""Çevrim dışı çevresel laboratuvar veri analizi."""
import argparse
from pathlib import Path
from kaynak.veri_okuma import oku
from kaynak.veri_dogrulama import dogrula
from kaynak.analiz import ozetle
from kaynak.raporlama import yaz
from kaynak.grafik import yaz as grafik_yaz
from kaynak.hata_yonetimi import hazirla


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Sıcaklık ve nem ölçüm dosyası")
    parser.add_argument("--cikti", type=Path, required=True, help="Yeni çıktı klasörü")
    args = parser.parse_args(argv)
    log = hazirla()
    try:
        veriler = dogrula(oku(args.csv))
        ozet = ozetle(veriler)
        args.cikti.mkdir(parents=True, exist_ok=False)
        yaz(ozet, args.cikti)
        grafik_yaz(veriler, args.cikti / "grafik.svg")
    except (OSError, ValueError, OverflowError) as hata:
        log.error("%s", hata)
        return 2
    log.info("Raporlar oluşturuldu: %s", args.cikti)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
