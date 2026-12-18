# Model inceleme ve Linux ayar kaydı

18 Aralık 2026 tarihinde kullanıcı tarafından sağlanan altı STL parçası için yerel 3B inceleme ekranı hazırlandı. Parça koordinatları ve kaynak dosyalar korunur. Model birimleri STL içinde tanımlanmadığından boyutlar mm olarak etiketlenmez.

## Çalıştırma

Depo kökünde şu komutu çalıştırın.

```bash
python3 simulasyon/model-inceleme/baslat.py
```

Tarayıcıda http://127.0.0.1:8766 adresini açın. Sunucu yalnızca yerel makineye bağlanır. Yerel Three.js r170 dosyaları kullanıldığı için ilk edinimden sonra internet gerekmez. WebGL destekli tarayıcı gereklidir. HTML dosyasını çift tıklamak yerine bu sunucuyu kullanın.

## Görünüm ayarları

| Kontrol | Başlangıç | Etkisi |
|---|---|---|
| Kamera | Perspektif | Perspektif, yan ve ön yönler arasında geçiş |
| Parça görünürlüğü | Altı parça açık | Seçili parçayı gizler veya gösterir |
| Gövde saydamlığı | %100 | Gövde malzemelerinin saydamlığını değiştirir, karbon çerçeve korunur |
| Tel kafes | Kapalı | Üçgen yüzeyleri çizgi olarak gösterir |
| Görünümü sıfırla | Düğme | Kamera, parça seçimi, saydamlık ve tel kafesi başlangıca getirir |
| Fare | Sürükleme ve tekerlek | Döndürme ve yakınlaşma |
| Dokunmatik | Bir veya iki parmak | Döndürme ve yakınlaşma |

## Model envanteri

Dosya bütünlük değerleri `simulasyon/model-inceleme/envanter.json` dosyasındadır. Orijinal STL dosyaları `modeller` klasöründe yer alır.

| Dosya | Üçgen sayısı |
|---|---:|
| CarbonFrame.stl | 7072 |
| FrontBody.stl | 12676 |
| Hatch.stl | 1812 |
| MidBody.stl | 35372 |
| NoseCone.stl | 7050 |
| TailCone.stl | 6706 |

## Donanım listesinin kaydı

Kaynak Excel çalışma sayfası Sayfa1 içinde A1–F11 aralığı incelendi. Listede Mamba MK4 F722 FC ve 55A ESC, RadioMaster Pocket ELRS, RP1 V2 alıcı, FPV kamera ve gözlük, Mamba GPS M10 Pro, 6S batarya, pervane ve motor başlıkları var. Bu kayıt kaynak listedeki adları aktarır. Satın alma veya uyumluluk doğrulaması yapılmadı.

Batarya satırında B9 hücresi 1500 mAh yazarken C9 bağlantı metni 1600 mAh içeriyor. Pervane satırında B10 hücresi 5 inç yazarken C10 bağlantısında 5,5 inç ifadesi var. Ürün etiketleriyle teyit edilmeden tek bir teknik değer kabul edilmedi. Excel dosyası değiştirilmedi.

## Betaflight ile kullanım

Linux için Betaflight App 2026.12.2 önceki kurulumda resmî paketten açıldı. Bu 3B ekran ayrı bir yerel uygulamadır. STL dosyaları Betaflight'a uçuş ayarı olarak aktarılmaz. Bu çalışma görünüm ayarlarını kaydeder. Uçuş kartı ayarları okunmadı ve değiştirilmedi.

## Görseller

![Perspektif görünüm](gorseller/01-perspektif.png)

Şekil 1. Tüm parçalar görünür ve saydamlık %100.

![Yan görünüm](gorseller/02-yan.png)

Şekil 2. Kaynak koordinatlarla yan görünüm.

![Parça görünürlüğü](gorseller/03-parca-gorunurlugu.png)

Şekil 3. Ön gövde gizli, gövde saydamlığı %40. Bu tercih içte kalan parçaları görsel olarak ayırt etmek içindir.

## Doğrulama

Chrome üzerinde altı modelin yüklenmesi, görünürlük, saydamlık, tel kafes, tüm görünüm ayarlarının sıfırlanması, 390 piksel genişlikte yatay taşma ve JavaScript hataları kontrol edildi. Sonuçlar `dogrulama.json` içinde kayıtlıdır. Mobil kontrol tarayıcı görünümüyle yapıldı. Gerçek mobil cihaz testi yapılmadı.

## Kaynaklar

- Kullanıcının sağladığı altı STL dosyası ve Excel çalışma sayfası, 17 Aralık 2026 tarihli dosya grubu.
- [Betaflight resmî indirmeleri](https://downloads.betaflight.com/), erişim 18 Aralık 2026.
- [Three.js r170](https://github.com/mrdoob/three.js/tree/r170), MIT lisansı, yerel kopya `vendor/LICENSE` içinde. Erişim 18 Aralık 2026.
