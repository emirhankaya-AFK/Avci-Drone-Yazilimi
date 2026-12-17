# Academic Data Lab — sıfırdan Python ile veri raporlama

**Türkçe** · [🇬🇧 English](README.en.md)

## Başlangıç rehberleri

- [Sıfırdan kurulum, indirme ve çalıştırma rehberi](docs/REHBER.md)
- [Installation and usage guide (English)](docs/GUIDE.en.md)
- [Yazılım kapsamı ve kodların konumu](docs/YAZILIM_KAPSAMI.md)
- [Yerel test sonuçları](TEST_RESULTS.md)
- [SUBÜ 2026–2027 teslim takvimi ve kontrol listesi](docs/SUBU_TESLIM_TAKIBI.md)

Bağımsız ve çevrimdışı eğitim örneği. Bir sınıfın **sentetik ortam sıcaklığı** listesini temel betimsel istatistikler, insan tarafından okunabilir rapor ve grafik hâline getirir. Gerçek deney verisi değildir; donanım bağlantısı, telemetri, uçuş kontrolü, hedef takibi veya müdahale işlevleri içermez.

## 1. Ne öğreneceğiz?

- CSV dosyasının ne olduğunu ve sütunların anlamını.
- Python ile dosya okuma, sayısal veri doğrulama ve fonksiyon kullanımı.
- Ortalama, medyan, minimum, maksimum ve örnek standart sapması.
- JSON, Markdown ve SVG çıktılarının farkları.
- Otomatik birim testleri ve yeniden üretilebilir deney dokümantasyonu.

## 2. Kurulum

Python 3.10 veya üzeri gerekir. Python, https://www.python.org/downloads/ adresinden edinilebilir. Üçüncü taraf paket, API anahtarı, ücretli hizmet veya donanım gerekmez.

Bu klasörü yerel bilgisayarınıza indirdikten sonra terminali klasörde açın:

```bash
python --version
python lab.py
python -m unittest discover -s tests -v
```

Linux'ta `python` komutu bulunmuyorsa `python3`, Windows'ta gerekirse `py` kullanın. Çıktı klasörü varsayılan olarak `output/` olur. Alternatif klasör: `python lab.py --output classroom-report`.

## 3. Dosya yapısı

| Dosya | Görev |
| --- | --- |
| lab.py | CSV okuma, doğrulama, istatistik, Markdown ve SVG üretme |
| data/synthetic_room_temperature.csv | Altı yapay örnek, °C |
| tests/test_lab.py | Veri doğrulama ve temel istatistik testleri |
| tests/test_cli.py | Komut satırı, hata yolları ve tekrarlanabilirlik testleri |
| .gitignore | Geçici çıktıları ve Python önbelleğini sürüm kontrolü dışında tutar |

## 4. Girdi ve çıktı

CSV (Comma-Separated Values) metinsel bir tablo biçimidir. `sample_id` örnek kimliği; `temperature_c` santigrat cinsinden sentetik sınıf sıcaklığıdır. Örnekler 21, 22, 23, 24, 25, 26 °C olarak elle oluşturulmuştur. CLI yalnızca bu yerleşik eğitim dosyasını okur. Dosyada gerçek sensör ölçümü yoktur.

Akış: yerleşik CSV → veri doğrulama → betimsel istatistik → rapor ve grafik.

Sonuçta `output/` içinde:

- **summary.json**: sayısal özet, birim ve veri kökeni.
- **report.md**: akademik örnek sonuç tablosu ve kanıt durumu.
- **chart.svg**: tarayıcıda açılabilen sabit sütun grafiği.

Örnek veri için beklenen değerler: n = 6; ortalama = 23,5 °C; medyan = 23,5 °C; en düşük = 21 °C; en yüksek = 26 °C; örnek standart sapması ≈ 1,8708 °C.

## 5. Kullanılan temel yöntem

Ortalama, sayıların toplamının sayı adedine bölünmesidir. Medyan sıralı dizinin ortasındaki değerdir; eleman sayısı çiftse ortadaki iki değer ortalanır. Örnek standart sapması, değerlerin örnek ortalaması çevresindeki yayılımını gösterir ve en az iki gözlem gerektirir. Tek gözlem için standart sapma alanı JSON'da null bırakılır.

## 6. Test ve kanıt

`python -m unittest discover -s tests -v` komutu deneme testlerini çalıştırır. Testler eksik/tekrarlı kimlik, eksik veya fazla sütun, bozuk sayı, sonsuz/NaN değerler, örnek aralık sınırları, elle doğrulanabilir istatistikler, SVG biçimi, kaynak etiketleri ve çıktı dosyalarını kontrol eder. Bunlar bağımsız sınıf örneğinin yazılım testleridir; gerçek bir fiziksel deney veya sistem performansı hakkında kanıt değildir.

## 7. Sınırlar ve tekrarlanabilirlik

Python sürümünü, çalıştırma tarihini, kullanılan commit kimliğini ve test özetini not edin. Çıktıları gerçek ölçüm gibi sunmayın. Bu örnekte bağımlılık gerektirmeyen Python standart kütüphanesi tercih edildi; NumPy, Pandas veya Matplotlib kurulması bu çalışma için gerekli değildir.

Resmi kaynaklar: [Python öğreticisi](https://docs.python.org/3/tutorial/), [csv modülü](https://docs.python.org/3/library/csv.html), [statistics modülü](https://docs.python.org/3/library/statistics.html), [unittest](https://docs.python.org/3/library/unittest.html).

## Betaflight ve akademik uygulama durumu

Betaflight arayüzü raporda yalnızca kavramsal olarak ele alınmaktadır. Gerçek proje yapılandırması, fiziksel sistemin çalışması ve donanım uyumluluğu doğrulanmamıştır. Bağımsız Academic Data Lab için güncel yerel test sonucu 26/26'dir; bu sonuç bir hava aracının doğrulanması anlamına gelmez. [Ayrıntılı rehber ve eksikler](docs/REHBER.md), [yazılım kapsamı](docs/YAZILIM_KAPSAMI.md).


**CI kanıtı:** [GitHub Actions #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50150530650) — 26/26 bağımsız eğitim testi ve örnek çıktı üretimi başarılı (17 Aralık 2026, push koşumu).
