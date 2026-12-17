# İlk yerel doğrulama kaydı

- Tarih: 17 Aralık 2026.
- Ortam: Python 3.12.16.
- Komut: `python -m unittest discover -s tests -v`.
- Sonuç: 18/18 test başarılı.
- Uçtan uca örnek: `python lab.py` ile summary.json, report.md, chart.svg üretildi.
- Veri: altı sentetik sınıf sıcaklığı örneği.
- Beklenen ve elde edilen ortalama: 23,5 °C.
- Elde edilen örnek standart sapması: 1,8708 °C.

Bu kayıt yerel çalıştırmayı belgeler. GitHub Actions koşumu veya gerçek fiziksel deney sonucunu ifade etmez.

## Genişletilmiş yerel doğrulama — 17 Aralık 2026

Python 3.12.16, `python -m unittest discover -s tests -v`: **26/26 başarılı** (18 önceki + 8 yeni test). `python -m compileall -q lab.py tests` başarılı.

Yeni testler: yardım, tanınmayan argüman, farklı çalışma dizini, dosya olarak seçilmiş geçersiz çıktı yolu, iki bağımsız çalıştırmada byte düzeyinde aynı çıktı, SVG sütun sayısı ve JSON örnek sayısı tutarlılığı, UTF-8 BOM ve tüm beklenen istatistiklerin doğrulanması.

Örnek veri hâlâ sentetik sınıf sıcaklığıdır. Sonuçlar donanım, uçuş veya fiziksel deney doğrulaması değildir. GitHub Actions, aşağıdaki koşum kaydıyla doğrulanmıştır.

Testlerin eklendiği commit: `e3cb523106ed9a27b836512e1ed5e9ab3494e339`.

## GitHub Actions — gerçek push koşumu

- [Academic Data Lab tests #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50150530650) (17 Aralık 2026).
- Commit: `7e8f07f743eb399560e91254debab04279f12a5f`.
- İş: unit-tests; sonuç: başarılı.
- Derleme kontrolü, 26/26 test ve altı sentetik örnekten çıktı üretimi loglarda doğrulandı.
- Bu CI kontrolü, herhangi bir fiziksel sistemin doğrulanması değildir.
