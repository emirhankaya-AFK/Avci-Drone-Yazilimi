import unittest
from kaynak.veri_dogrulama import dogrula


class DogrulamaTesti(unittest.TestCase):
    def test_gecerli(self):
        self.assertEqual(dogrula([{"sicaklik_c":"22","nem_yuzde":"50"}]), {"sicaklik_c":[22.0],"nem_yuzde":[50.0]})

    def test_gecersiz(self):
        for sicaklik,nem in [("nan","50"),("inf","50"),("20","101"),("20","-1"),("x","50"),("20",None),("-300","50")]:
            with self.subTest(sicaklik=sicaklik,nem=nem):
                with self.assertRaises(ValueError):
                    dogrula([{"sicaklik_c":sicaklik,"nem_yuzde":nem}])

    def test_fazla_sutun(self):
        with self.assertRaises(ValueError):
            dogrula([{"sicaklik_c":"20","nem_yuzde":"40",None:["1"]}])

    def test_bos(self):
        with self.assertRaises(ValueError):
            dogrula([])
