"""Sentetik yönelim hesabı için matematiksel doğrulamalar."""

import csv
import tempfile
import unittest
from math import isclose, pi
from pathlib import Path

from simulasyon.ornek import main, uret
from simulasyon.yonelim import ilerlet, norm, vektor_dondur


class YonelimTesti(unittest.TestCase):
    def test_sabit_hizda_ceyrek_tur(self):
        q = ilerlet((1, 0, 0, 0), (0, 0, pi / 2), 1)
        x, y, z = vektor_dondur(q, (1, 0, 0))
        self.assertTrue(isclose(x, 0, abs_tol=1e-12))
        self.assertTrue(isclose(y, 1, abs_tol=1e-12))
        self.assertTrue(isclose(z, 0, abs_tol=1e-12))
        self.assertTrue(isclose(norm(q), 1, abs_tol=1e-12))

    def test_sifir_hiz_ve_gecersiz_girdi(self):
        self.assertEqual(ilerlet((1, 0, 0, 0), (0, 0, 0), 0.1), (1, 0, 0, 0))
        with self.assertRaises(ValueError):
            ilerlet((1, 0, 0, 0), (0, 0, float("nan")), 0.1)
        with self.assertRaises(ValueError):
            ilerlet((1, 0, 0, 0), (0, 0, 0), 0)

    def test_ornek_dosyasi(self):
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d) / "yonelim.csv"
            self.assertEqual(main(["--cikti", str(yol)]), 0)
            with yol.open(encoding="utf-8", newline="") as dosya:
                satirlar = list(csv.DictReader(dosya))
            self.assertEqual(len(satirlar), len(list(uret())))
            self.assertEqual(satirlar[0]["q_w"], "1.0")
            self.assertGreater(float(satirlar[-1]["q_y"]), 0)
            with self.assertRaises(FileExistsError):
                main(["--cikti", str(yol)])
