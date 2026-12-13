"""Çevrim dışı çevresel laboratuvar veri analizi."""
import argparse
from pathlib import Path
import shutil
import tempfile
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
        if args.cikti.exists():
            raise FileExistsError("Çıktı klasörü zaten var; yeni bir yol seçin.")
        args.cikti.parent.mkdir(parents=True, exist_ok=True)
        gecici = Path(tempfile.mkdtemp(prefix=".rapor-", dir=args.cikti.parent))
        try:
            yaz(ozet, gecici)
            grafik_yaz(veriler, gecici / "grafik.svg")
            if args.cikti.exists():
                raise FileExistsError("Çıktı klasörü zaten var; yeni bir yol seçin.")
            gecici.rename(args.cikti)
        finally:
            if gecici.exists():
                shutil.rmtree(gecici)
    except (OSError, ValueError, OverflowError) as hata:
        log.error("%s", hata)
        return 2
    log.info("Raporlar oluşturuldu: %s", args.cikti)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
