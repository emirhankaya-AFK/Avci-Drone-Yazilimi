import unittest
from kaynak.analiz import ozetle


class AnalizTesti(unittest.TestCase):
    def test_istatistik(self):
        sonuc = ozetle({"sicaklik_c":[1,2,3]})["sicaklik_c"]
        self.assertEqual(sonuc["adet"],3)
        self.assertEqual(sonuc["ortalama"],2)
        self.assertEqual(sonuc["medyan"],2)
        self.assertEqual(sonuc["minimum"],1)
        self.assertEqual(sonuc["maksimum"],3)
        self.assertAlmostEqual(sonuc["standart_sapma"],(2/3)**0.5)

    def test_tek_olcum(self):
        self.assertEqual(ozetle({"nem_yuzde":[50]})["nem_yuzde"]["standart_sapma"],0)
