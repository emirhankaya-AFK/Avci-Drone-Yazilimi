# Sıfırdan kurulum ve kullanım rehberi

**Türkçe** · [🇬🇧 English](GUIDE.en.md) · [Türkçe README](../README.md)

## Başlangıç: Betaflight ve yazılımın mevcut durumu

Betaflight, gömülü aygıt yazılımı ekosistemidir; App/Configurator bunun kullanıcı arayüzü olarak incelenmektedir. Tasarım raporundaki Setup, Configuration, Receiver, Modes, Sensors, Blackbox ve CLI adları yalnızca arayüz kavramlarını tanıtır. Görseller temsili olup gerçek proje yapılandırması değildir.

**Yapılandırma kaydının durumu:** Projede doğrulanmış gerçek firmware sürümü, donanım uyumluluk kanıtı, gerçek yapılandırma kayıtları ve yetkili akademik doğrulama kayıtları bulunmamaktadır. Her kaydın kaynağı, tarihi, sürümü ve kanıt niteliği ayrı belirtilmelidir. Uçuş ayarı, sayısal parametre ya da hedef önleme işlevine ilişkin uygulama talimatı bu çalışma kapsamında verilmemektedir.

**Bilgisayar üzerinde gerçekleşen kısım:** Academic Data Lab, gerçek hava aracından tamamen bağımsız, çevrimdışı eğitim yazılımıdır. Yerleşik sentetik sınıf sıcaklığı verisini işler; temel istatistikleri, JSON ve Markdown raporlarını, SVG grafiğini üretir. Genişletilmiş yerel doğrulamada 26/26 test başarılıdır. Bu kanıt, yalnızca söz konusu eğitim modülüne aittir.


## 0. Çalışmanın amacı

Bu rehber bağımsız, tamamen çevrimdışı bir Python eğitim uygulamasını kurmayı, çalıştırmayı, kaynak kodunu okumayı ve sonuçları belgelemeyi öğretir. Kullanılan veri sentetik sınıf sıcaklığıdır. Herhangi bir hava aracını veya elektronik kartı bağlamak gerekmez.

## 1. Yazılım dosyalarını edinme

GitHub'da `academic-data-lab` klasöründeki aşağıdaki dosyaları açıp **Raw / Download raw file** seçeneğiyle aynı klasör yapısına kaydedin. Dosyanın tarayıcı tarafından .txt olarak yeniden adlandırılmadığını kontrol edin.

| Dosya | Nereye kaydedilir? |
| --- | --- |
| [lab.py](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/blob/academic-data-lab-20261217/academic-data-lab/lab.py) | academic-data-lab/lab.py |
| [Örnek CSV](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/blob/academic-data-lab-20261217/academic-data-lab/data/synthetic_room_temperature.csv) | academic-data-lab/data/synthetic_room_temperature.csv |
| [Temel testler](../tests/test_lab.py) | academic-data-lab/tests/test_lab.py |
| [Komut satırı testleri](../tests/test_cli.py) | academic-data-lab/tests/test_cli.py |
| [README](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/blob/academic-data-lab-20261217/academic-data-lab/README.md) | academic-data-lab/README.md |

```text
academic-data-lab/
├── lab.py
├── data/
│   └── synthetic_room_temperature.csv
├── tests/
│   ├── test_lab.py
│   └── test_cli.py
├── README.md
├── README.en.md
└── docs/
    ├── REHBER.md
    ├── GUIDE.en.md
    └── YAZILIM_KAPSAMI.md
```

## 2. Python nedir ve nasıl kurulur?

Python, genel amaçlı bir programlama dilidir. Bu örnekte yorumlayıcı, yazdığımız programı yürütür. Üçüncü taraf kütüphane yüklemek gerekmez.

### Windows 10/11

1. [Python'un resmi indirme sayfasını](https://www.python.org/downloads/) açın.
2. Windows için sunulan kararlı Python 3 sürümünü işletim sisteminize uygun olarak kurun. Bu proje 3.10 ve üzerini hedefler; yerel doğrulama 3.12.16 üzerinde yapılmıştır.
3. Başlat menüsünden PowerShell veya Windows Terminal'i açın. Kurulumdan sonra yeni terminal penceresi açmak gerekebilir.
4. Şu komutlarla sürümü kontrol edin:

```powershell
py --version
python --version
```

İkisinden birinin Python 3.10 veya üzerini göstermesi yeterlidir. Aşağıdaki örneklerde `py` kullanılmıştır; sisteminizde sadece `python` çalışıyorsa o komutu kullanın.

### Linux (Ubuntu / Debian)

Önce kurulu sürümü kontrol edin:

```bash
python3 --version
```

Python yoksa işletim sisteminin paket yöneticisinden Python 3 ve sanal ortam paketini kurabilirsiniz:

```bash
sudo apt update
sudo apt install python3 python3-venv
```

Başka Linux dağıtımlarında paket yöneticisi ve paket adları farklı olabilir. Sistemdeki Python sürümü 3.10'dan eskiyse, dağıtımınızın desteklediği güncel Python sürümünü kullanın.

### macOS

`python3 --version` ile başlayın. Gerekiyorsa Python'un resmi indirme sayfasındaki macOS paketini kullanın; yeniden terminal açarak sürümü kontrol edin.

## 3. Klasöre geçme

Dosyaları kaydettiğiniz **academic-data-lab** klasöründe terminal açın. Terminalde geçerli dizinde `lab.py` ve `data` klasörünün bulunduğundan emin olun.

Windows PowerShell:

```powershell
Get-Location
Get-ChildItem
```

Linux/macOS:

```bash
pwd
ls
```

## 4. İsteğe bağlı sanal ortam

Bu örnekte bağımlılık olmadığı için sanal ortam zorunlu değildir. Ancak başka Python çalışmalarından yalıtmak için kullanılabilir.

Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe lab.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Linux/macOS:

```bash
python3 -m venv .venv
.venv/bin/python --version
.venv/bin/python lab.py
.venv/bin/python -m unittest discover -s tests -v
```

Bu şekilde sanal ortamı ayrıca etkinleştirmeden kendi yorumlayıcısını kullanıyoruz.

## 5. İlk çalıştırma

Sanal ortam kullanmıyorsanız:

Windows: `py lab.py`

Linux/macOS: `python3 lab.py`

Program yalnızca beraberinde gelen altı sentetik sıcaklık örneğini okur. Başarılı çalıştırma sonunda `output/` klasörü oluşur.

- summary.json: makine tarafından okunabilir istatistik özeti.
- report.md: açıklamalı sonuç tablosu.
- chart.svg: tarayıcıyla açılabilen sütun grafiği.

Dosyaları çift tıklayarak veya bir metin düzenleyicisiyle açabilirsiniz. SVG grafiği yereldir; internete bağlanmaz. Örnek veri ortalaması 23,5 °C, örnek standart sapması yaklaşık 1,8708 °C olmalıdır.

## 6. Testler

Windows: `py -m unittest discover -s tests -v`

Linux/macOS: `python3 -m unittest discover -s tests -v`

Mevcut test kümesinde 26 test vardır (iki test dosyası birlikte). Tamamı başarılıysa terminalde `OK` görünür. Test başarısı yalnızca bu bağımsız örneği doğrular; bir fiziksel sistemin performansını kanıtlamaz. İlk yerel doğrulama sonucu [TEST_RESULTS.md](../TEST_RESULTS.md) dosyasında kayıtlıdır.

## 7. Sık karşılaşılan sorunlar

| Sorun | Çözüm |
| --- | --- |
| Python komutu bulunamadı | Kurulumu tamamlayın, yeni terminal açın; Windows'ta py, Linux'ta python3 deneyin. |
| lab.py bulunamadı | Terminalin academic-data-lab klasöründe olduğunu kontrol edin. |
| CSV bulunamadı | Örnek dosyanın data/synthetic_room_temperature.csv yolunda olduğunu denetleyin. |
| Testler bulunamadı | tests/test_lab.py ve tests/test_cli.py dosyalarını ve komutun çalıştığı klasörü kontrol edin. |
| Çıktı yazılamadı | Yazma izniniz olan bir klasörü --output ile belirtin. |

## 8. Betaflight ile ilgili kavramsal bilgiler

Betaflight bir açık kaynak aygıt yazılımı projesinin adıdır; resmi tanıtımında bir kısaltmanın açılımı olarak sunulmaz. Firmware terimi cihaz üzerinde çalışan gömülü yazılımı ifade eder. Betaflight App/Configurator ise ilgili yazılım ekosisteminin kullanıcı arayüzüdür. Bu kavramlar tasarım raporunda teorik olarak ele alınmıştır.

Bu Python eğitim örneği Betaflight'tan bağımsızdır. Bir donanıma bağlanmaz, firmware yüklemez, uçuş ayarları yapmaz ve gerçek hava aracı verisi işlemez. Donanım üzerinde veya uçuşla ilgili bir uygulamanın hazır ya da doğrulanmış olduğu iddia edilmemektedir.

Genel kavramsal kaynak: [Betaflight resmi proje sitesi](https://betaflight.com/).

## 9. Kaynaklar

- [Python resmi indirmeler](https://www.python.org/downloads/)
- [Python öğreticisi](https://docs.python.org/3/tutorial/)
- [Sanal ortam belgeleri](https://docs.python.org/3/tutorial/venv.html)
- [unittest dokümantasyonu](https://docs.python.org/3/library/unittest.html)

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
- GitHub Actions: [50162210548 numaralı otomatik koşum](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50162210548) başarılı; yalnızca bağımsız eğitim örneğinin doğrulamasıdır.
- Gerçek laboratuvar verisi: bu örnekte yoktur; sentetik veri kullanılmaktadır.
- Betaflight ve donanım: gerçek sürüm, uygunluk, yapılandırma ve deney kayıtları akademik olarak doğrulanmamıştır.
- Fiziksel sistemin çalışması ve güvenliği: bu çalışma tarafından doğrulanmamıştır.


Güncel test paketinde `tests/test_lab.py` ile birlikte `tests/test_cli.py` dosyası da aynı `tests/` klasörüne indirilmelidir. 26 testin yerel kayıtları [TEST_RESULTS.md](../TEST_RESULTS.md) dosyasında bulunur.


**CI kanıtı:** [GitHub Actions #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50150530650) — 26/26 bağımsız eğitim testi ve örnek çıktı üretimi başarılı (17 Aralık 2026, push koşumu).
