import tempfile
import unittest
from pathlib import Path
from kaynak.veri_okuma import oku


class OkumaTesti(unittest.TestCase):
    def dene(self, icerik):
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d) / "veri.csv"
            yol.write_text(icerik, encoding="utf-8")
            return oku(yol)

    def test_gecerli(self):
        self.assertEqual(self.dene("sicaklik_c,nem_yuzde\n22,50\n"), [{"sicaklik_c":"22","nem_yuzde":"50"}])

    def test_yanlis_baslik(self):
        with self.assertRaises(ValueError):
            self.dene("x,y\n1,2\n")

    def test_bos(self):
        with self.assertRaises(ValueError):
            self.dene("sicaklik_c,nem_yuzde\n")
