# Kullanım kılavuzu

## Veri biçimi

CSV UTF-8 kodlamalı olmalı, başlıkları yalnızca sicaklik_c ve nem_yuzde içermelidir. Örnek:

```csv
sicaklik_c,nem_yuzde
21.5,45
22.0,47
22.5,46
```

Bu örnek temsili laboratuvar verisidir, uçuş verisi değildir.

## Çalıştırma

```bash
python main.py ornekler/laboratuvar.csv --cikti deney_01
```

| Dosya | İçerik |
| --- | --- |
| ozet.json | Makine tarafından okunabilir istatistik |
| ozet.csv | Hesap tablosu uyumlu istatistik |
| grafik.svg | Tarayıcıda açılabilen ölçüm grafiği |

Ortalama, medyan, en küçük ve en büyük değer, ölçüm sayısı ve popülasyon standart sapması hesaplanır. Grafik yatay eksende kayıt sırasını gösterir; zaman aralığı bilgisi içermediği için zaman grafiği değildir.

## Hata durumları

Eksik sütun, boş veri, sayısal olmayan değer, NaN, sonsuz değer veya yüzde 0–100 aralığı dışındaki nem ölçümü reddedilir. Var olan çıktı klasörünün üzerine yazılmaz. Hatalı çalıştırmada çıkış kodu 2'dir. Rapor dosyaları önce geçici klasörde tamamlanır; yazma hatasında geçici dosyalar silinir ve eksik rapor klasörü bırakılmaz.

## Sınırlamalar

Program ölçüm cihazı bağlamaz, uçuş kontrolü yapmaz, veri toplamayı otomatikleştirmez. Sonuçlar kullanılan veri setinin kalitesine bağlıdır.
