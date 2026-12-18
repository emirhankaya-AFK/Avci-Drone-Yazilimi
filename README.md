# VTOL tasarım projesi: Betaflight entegrasyon planı ve yazılım prototipleri

## Modelimizle Betaflight denemesi

[Ders modeli, sanal bağlantı ve ayar adımları](belgeler/betaflight-model/README.md).
Kendi modelimiz Betaflight kaynak kopyasının Setup ekranına eklenmiştir.


## Betaflight arayüz kaydı

Resmî Betaflight App ekranları, uygulama tercihleri ve Word raporu için
[Betaflight belgesini](belgeler/betaflight/README.md) açın.
Kayıt, kullanıcının isteğiyle uçuş kartı bağlanmadan hazırlandı.


## 1. Projenin amacı

Bu depo, dört motorlu ve servosuz VTOL tail-sitter bitirme çalışmasının yazılım tasarımını, planlanan Betaflight entegrasyonunu ve bilgisayarda çalıştırılabilen prototipleri belgeler. Türkçe hazırlanacak olan kaynak kodlar ve kullanım kılavuzu, yazılımın anlaşılabilir, tekrar üretilebilir ve test edilebilir olmasını amaçlar.

## 2. Kapsam

- CSV biçimindeki örnek laboratuvar ölçümlerini okuma ve doğrulama.
- Sıcaklık ve nem gibi bağımsız çevresel ölçümleri istatistiksel olarak değerlendirme.
- Grafik, tablo ve JSON raporu üretme.
- Yazılım hatalarını kaydetme ve otomatik testlerle doğrulama.
- Betaflight kavramları, genel arayüzü ve sürüm dokümantasyonu hakkında akademik bilgi.
- Önceden tanımlı açısal hızla çalışan, çevrim dışı kuaterniyon yönelim örneği.

Bu depo gerçek uçuş kontrolü, hedef tespiti veya takibi, önleme, angajman, operasyonel uçuş yapılandırması ya da araç kumandası içermez. Veri analizi aracı uçuş sistemine bağlanmadan çalışacak şekilde planlanmıştır.

## 3. Planlanan Betaflight entegrasyonu

Tasarım hedefi, ekip tarafından doğrulanan uçuş kontrol kartında uygun Betaflight firmware'inin kullanılması ve uçuş sistemiyle ilgili bileşenlerin gerçek donanım üzerinde ayrı ayrı doğrulanmasıdır. Planlanan çalışma sırası: kartın model ve revizyon kimliğini belgelemek, firmware ve uygulama uyumluluğunu incelemek, mevcut yapılandırmayı yedeklemek, kart üzerinde kurulum ve bağlantıları kayıt altına almak, masaüstü güvenlik kontrollerini yürütmek ve ancak doğrulanmış testlerden sonra sonuçları akademik rapora geçirmek. Bu aşamaların hiçbiri depodaki Python kodu çalıştırılarak gerçekleşmez.

Rapor anlatımı için: “Projede Mamba MK4 F722 ve dört kanallı ESC seçilmiştir. Betaflight tabanlı gömülü yazılımın, kart ve firmware uyumluluğu doğrulandıktan sonra ekip tarafından uygulanması; sensör, alıcı, güç sistemi ve dört motor arayüzünün ayrı test kayıtlarıyla değerlendirilmesi planlanmaktadır. Bilgisayar ortamındaki kuaterniyon örneği yalnız yönelim matematiğini açıklar. Gerçek karta yükleme, fiziksel motor tepkisi ve uçuş başarımı bu sürümde doğrulanmış sonuç değildir.”

Kart revizyonu, firmware sürümü, bağlantı şeması ve test kayıtları elde edilmeden karta özel ayar değeri veya uçuşa hazır olma iddiası yazılmaz.

## 4. Kullanılacak teknolojiler

| Teknoloji | Planlanan görev |
| --- | --- |
| Python | Veri okuma, doğrulama ve analiz |
| CSV / JSON | Girdi ve çıktı dosyaları |
| Python standart kütüphanesi | SVG ölçüm grafikleri; harici bağımlılık yok |
| unittest | Birim ve işlev testleri |
| Git / GitHub | Sürüm takibi ve dokümantasyon |
| GitHub Actions | Otomatik test altyapısı |

## 5. Dosya ve klasör yapısı

```text
Avci-Drone-Yazilimi/
├── README.md
├── LICENSE
├── .gitignore
├── main.py
├── requirements.txt
├── kaynak/
│   ├── __init__.py
│   ├── veri_okuma.py
│   ├── veri_dogrulama.py
│   ├── analiz.py
│   ├── grafik.py
│   ├── raporlama.py
│   └── hata_yonetimi.py
├── simulasyon/
│   ├── __init__.py
│   ├── yonelim.py
│   └── ornek.py
├── ornekler/
│   └── laboratuvar.csv
├── testler/
│   ├── __init__.py
│   ├── test_veri_okuma.py
│   ├── test_veri_dogrulama.py
│   ├── test_analiz.py
│   ├── test_raporlama.py
│   └── test_yonelim.py
└── belgeler/
    ├── kurulum.md
    ├── kullanim.md
    ├── betaflight_genel_bilgi.md
    ├── yonelim_simulasyonu.md
    └── test_sonuclari.md
```

## 6. Modüllerin görevleri

| Dosya | Planlanan görev |
| --- | --- |
| main.py | Çevrim dışı analiz uygulamasının giriş noktası |
| veri_okuma.py | Örnek CSV dosyalarının okunması |
| veri_dogrulama.py | Eksik, hatalı ve geçersiz değerlerin belirlenmesi |
| analiz.py | Ortalama, medyan, minimum, maksimum ve standart sapma |
| grafik.py | Ölçümlerin grafiklerle sunulması |
| raporlama.py | Analiz sonuçlarının dosyalara aktarılması |
| hata_yonetimi.py | Uygulama hatalarının kaydedilmesi |
| testler/ | Yazılım doğruluğunun test edilmesi |
| belgeler/ | Türkçe akademik dokümantasyon |
| simulasyon/ | Sentetik açısal hızla yönelim hesabı; uçuş kontrolü içermez |

## 7. Kurulum ve kullanım

Geliştirme ortamı için Python 3 ve Git planlanmaktadır. Depo aşağıdaki komutla indirilebilir:

```bash
git clone https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi.git
cd Avci-Drone-Yazilimi
```

Python 3.10 veya üzeri ile harici bağımlılık olmadan çalıştırılabilir:

```bash
python main.py ornekler/laboratuvar.csv --cikti cikti
python -m unittest discover -s testler -v
python -m simulasyon.ornek --cikti yonelim.csv
```

Çıktılar: `ozet.json`, `ozet.csv`, `grafik.svg`. Çıktı klasörü önceden mevcut olmamalıdır.

- [Kurulum](belgeler/kurulum.md)
- [Kullanım](belgeler/kullanim.md)
- [Betaflight genel bilgi](belgeler/betaflight_genel_bilgi.md)
- [Sentetik yönelim simülasyonu](belgeler/yonelim_simulasyonu.md)
- [Test planı](belgeler/test_sonuclari.md)

## 8. Geliştirme sırası

1. Dosya yapısının oluşturulması.
2. Çevrim dışı veri okuma ve doğrulama.
3. İstatistiksel analiz.
4. Grafik ve raporlama.
5. Hata yönetimi.
6. Birim testleri ve otomatik test altyapısı.
7. Türkçe kurulum ve kullanım kılavuzunun tamamlanması.

## 9. Mevcut durum

Çevrim dışı veri analizine ek olarak sentetik kuaterniyon yönelim hesabı bulunur. Gerçek kart için firmware, motor komutu veya operatör bağlantısı bulunmaz. Testlerin durumu ilgili commit'in GitHub Actions koşumundan kontrol edilmelidir.

## 10. Akademik rapor bağlantısı

Bitirme raporunun 4. Yazılım Tasarımı bölümünde bu depoya referans verilebilir. Depodaki gerçekleştirilmiş işlevler ile planlanan işlevler ayrı tutulmalıdır.

**Depo:** https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi

## 11. Lisans ve katkı

Kod MIT lisansı altındadır ([LICENSE](LICENSE)). Yalnız paylaşım hakkı bulunan içerikler eklenmelidir. Kişisel veriler, erişim anahtarları ve özel proje bilgileri depoya yüklenmemelidir.
