"""Sentetik sabit açısal hız için CSV yönelim izi üretir."""

import argparse
import csv
from math import radians
from pathlib import Path

from .yonelim import ilerlet, vektor_dondur


def uret(adim_s=0.1, toplam_s=2.0):
    """Sabit ve önceden seçilmiş 10 derece/s dönüşün matematiksel örneği."""
    if adim_s <= 0 or toplam_s <= 0 or toplam_s / adim_s > 100000:
        raise ValueError("Geçerli ve sınırlı zaman aralığı gerekli.")
    q = (1.0, 0.0, 0.0, 0.0)
    for i in range(int(round(toplam_s / adim_s)) + 1):
        t = i * adim_s
        x, y, z = vektor_dondur(q, (1.0, 0.0, 0.0))
        yield (t, *q, x, y, z)
        if i * adim_s < toplam_s:
            q = ilerlet(q, (0.0, radians(10.0), 0.0), adim_s)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cikti", required=True, type=Path, help="Yeni CSV dosyası")
    args = parser.parse_args(argv)
    with args.cikti.open("x", encoding="utf-8", newline="") as dosya:
        yazar = csv.writer(dosya)
        yazar.writerow(("zaman_s", "q_w", "q_x", "q_y", "q_z", "govde_x_x", "govde_x_y", "govde_x_z"))
        yazar.writerows(uret())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
