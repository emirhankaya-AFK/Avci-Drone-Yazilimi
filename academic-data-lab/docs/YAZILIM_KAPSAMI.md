# Yazılım kapsamı ve kodların konumu

## Mevcut çalışma

Bu depodaki `academic-data-lab/` dizini bağımsız eğitim amaçlı veri analizi ve raporlamanın kaynak kodlarını ve belgelerini içerir.

- **Kaynak kod:** [lab.py](../lab.py)
- **Kurulum rehberi:** [REHBER.md](REHBER.md)
- **Otomatik testler:** [tests/test_lab.py](../tests/test_lab.py)
- **Kanıt:** [TEST_RESULTS.md](../TEST_RESULTS.md)
- **Örnek veri:** [synthetic_room_temperature.csv](../data/synthetic_room_temperature.csv)

## Yazılım teknolojisi kavramları

Firmware, bir elektronik cihaz üzerinde çalışan yazılımı; masaüstü uygulaması, bilgisayar üzerinde çalışan yardımcı yazılımı; kaynak kod ise programın geliştirilebilir metinsel temsilini ifade eder. Betaflight, tasarım raporunda kavramsal olarak incelenen açık kaynak bir firmware ekosistemidir. Burada firmware, donanım bağlantısı veya uçuş işlevi geliştiren kaynak kod bulunmaz.

## Gelecek akademik çalışma

Bu klasörde bağımsız eğitim verilerinin dokümantasyonu, raporlama örnekleri, yazılım sürüm kayıtları ve otomatik test kanıtları için yer ayrılmıştır. Henüz gerçekleştirilmemiş çalışmalara tamamlanmış durumu atanmayacaktır. Depodaki ana dalı ve diğer mevcut dosyaları değiştirmeden bu bölümde çalışılmaktadır.

## Durum ayrımı

- Kurulum rehberi: hazır.
- Eğitim amaçlı Python modülü: yerel olarak çalıştırıldı.
- Otomatik testler: 26/26 yerel doğrulama.
- Gerçek fiziksel sistem ve donanım doğrulaması: gerçekleştirilmedi.

## Başlangıç: Betaflight ve yazılımın mevcut durumu

Betaflight, gömülü aygıt yazılımı ekosistemidir; App/Configurator bunun kullanıcı arayüzü olarak incelenmektedir. Tasarım raporundaki Setup, Configuration, Receiver, Modes, Sensors, Blackbox ve CLI adları yalnızca arayüz kavramlarını tanıtır. Görseller temsili olup gerçek proje yapılandırması değildir.

**Yapılandırma kaydının durumu:** Projede doğrulanmış gerçek firmware sürümü, donanım uyumluluk kanıtı, gerçek yapılandırma kayıtları ve yetkili akademik doğrulama kayıtları bulunmamaktadır. Her kaydın kaynağı, tarihi, sürümü ve kanıt niteliği ayrı belirtilmelidir. Uçuş ayarı, sayısal parametre ya da hedef önleme işlevine ilişkin uygulama talimatı bu çalışma kapsamında verilmemektedir.

**Bilgisayar üzerinde gerçekleşen kısım:** Academic Data Lab, gerçek hava aracından tamamen bağımsız, çevrimdışı eğitim yazılımıdır. Yerleşik sentetik sınıf sıcaklığı verisini işler; temel istatistikleri, JSON ve Markdown raporlarını, SVG grafiğini üretir. Genişletilmiş yerel doğrulamada 26/26 test başarılıdır. Bu kanıt, yalnızca söz konusu eğitim modülüne aittir.


## Akademik yardımcı yazılımın uygulama akışı

1. Rehberdeki Python kurulumunu doğrulayın.
2. Yalnızca Academic Data Lab dosyalarını kendi klasöründe edinin.
3. Yerleşik sentetik sınıf sıcaklığı örneğini çalıştırın.
4. Üretilen JSON, Markdown ve SVG dosyalarını inceleyin.
5. Bağımsız yazılım testlerini çalıştırın; tarihle birlikte kullanılan Python ve commit bilgilerini kaydedin.
6. Rapor çıktısının veri niteliğini ve test kanıtını tasarım raporuna işleyin.

İlk çalıştırmanın gerçek yerel kanıtı [TEST_RESULTS.md](../TEST_RESULTS.md) dosyasındadır. Bu akış bir hava aracının uygulama ya da operasyonel doğrulama planı değildir.

## Eksikler ve doğrulama durumu

- Akademik örnek: Python 3.12.16 üzerinde 26/26 yerel test başarılı; gerçek ölçüm değildir.
- GitHub Actions: doğrulanmış çalışma kaydı yok.
- Gerçek laboratuvar verisi: bu örnekte yoktur; sentetik veri kullanılmaktadır.
- Betaflight ve donanım: gerçek sürüm, uygunluk, yapılandırma ve deney kayıtları akademik olarak doğrulanmamıştır.
- Fiziksel sistemin çalışması ve güvenliği: bu çalışma tarafından doğrulanmamıştır.


**CI kanıtı:** [GitHub Actions #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50150530650) — 26/26 bağımsız eğitim testi ve örnek çıktı üretimi başarılı (17 Aralık 2026, push koşumu).
