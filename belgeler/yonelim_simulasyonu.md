# Sentetik yönelim simülasyonu

Bu örnek, bitirme çalışmasındaki tail-sitter aracın yönelimini anlatmak için
kuaterniyon kinematiği hesaplar. Bilgisayarda, önceden tanımlanmış sabit açısal
hızla çalışır. Sensör verisi almaz; uçuş kontrol kartına, Betaflight'a veya
motorlara bağlanmaz. Kontrol yasası, diferansiyel itki, geçiş uçuşu veya hedef
takibi içermez. Sonuç, fiziksel uçuş kararlılığına ilişkin doğrulama değildir.

## Çalıştırma

```bash
python -m simulasyon.ornek --cikti yonelim.csv
python -m unittest discover -s testler -v
```

CSV sütunları `zaman_s`, `(q_w, q_x, q_y, q_z)` ve başlangıçta gövde X ekseninde
olan birim vektörün üç referans bileşenidir. Program başlangıçta birim yönelim
seçer; gövde Y ekseninde sentetik 10 derece/s sabit açısal hız uygular.
Örnek veri ve sayısal sonuçlar gerçek uçuş ölçümü değildir.

Kodun ana hesapları: `simulasyon/yonelim.py`; tekrar üretilebilir örnek:
`simulasyon/ornek.py`; matematiksel kontroller: `testler/test_yonelim.py`.
