import csv
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch
from main import main
from kaynak.analiz import ozetle
from kaynak.raporlama import yaz
from kaynak.grafik import yaz as grafik_yaz


class RaporTesti(unittest.TestCase):
    def test_rapor(self):
        with tempfile.TemporaryDirectory() as d:
            ozet = ozetle({"sicaklik_c":[20,22]})
            j,c = yaz(ozet,d)
            self.assertEqual(json.loads(j.read_text(encoding="utf-8")),ozet)
            with c.open(encoding="utf-8-sig") as f:
                self.assertEqual(next(csv.DictReader(f))["ortalama"],"21")
            with self.assertRaises(FileExistsError):
                yaz(ozet,d)

    def test_svg(self):
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d)/"grafik.svg"
            grafik_yaz({"sicaklik_c":[20,20],"nem_yuzde":[50]},yol)
            self.assertTrue(ET.parse(yol).getroot().tag.endswith("svg"))

    def test_uçtan_uca(self):
        with tempfile.TemporaryDirectory() as d:
            giris = Path(d)/"veri.csv"
            cikti = Path(d)/"rapor"
            giris.write_text("sicaklik_c,nem_yuzde\n20,50\n22,55\n",encoding="utf-8")
            self.assertEqual(main([str(giris),"--cikti",str(cikti)]),0)
            self.assertEqual({p.name for p in cikti.iterdir()},{"ozet.json","ozet.csv","grafik.svg"})
            self.assertEqual(main([str(giris),"--cikti",str(cikti)]),2)

    def test_grafik_hatasi_eksik_rapor_birakmaz(self):
        with tempfile.TemporaryDirectory() as d:
            giris = Path(d) / "veri.csv"
            cikti = Path(d) / "rapor"
            giris.write_text("sicaklik_c,nem_yuzde\n20,50\n", encoding="utf-8")
            with patch("main.grafik_yaz", side_effect=OSError("Yazma hatası")):
                self.assertEqual(main([str(giris), "--cikti", str(cikti)]), 2)
            self.assertFalse(cikti.exists())
            self.assertEqual({p.name for p in Path(d).iterdir()}, {"veri.csv"})
