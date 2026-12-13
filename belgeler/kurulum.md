# Kurulum kılavuzu

Bu kılavuz bağımsız çevresel laboratuvar veri analizi programı içindir. Herhangi bir uçuş kartı veya ağ bağlantısı gerekmez.

## Gereksinimler

- Python 3.10 veya üzeri
- Git (alternatif: GitHub ZIP indirme)
- Terminal ve isteğe bağlı bir metin düzenleyici

## 1. Kaynak kodu edinme

```bash
git clone https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi.git
cd Avci-Drone-Yazilimi
python --version
```

Windows üzerinde python komutu çalışmıyorsa py -3 komutunu deneyin. Linux/macOS üzerinde python3 kullanılabilir.

## 2. Sanal ortam (isteğe bağlı)

```bash
python -m venv .venv
```

Windows PowerShell: `.venv\Scripts\Activate.ps1`

Linux/macOS: `source .venv/bin/activate`

Harici kütüphane olmadığı için pip kurulumu gerekmez.

## 3. Örnek çalıştırma

```bash
python main.py ornekler/laboratuvar.csv --cikti cikti
python -m unittest discover -s testler -v
```

Çıktı klasörünün daha önce mevcut olmaması gerekir. Tekrar çalıştırırken başka bir klasör adı kullanın. Raporlar bilgisayarda kalır.

## 4. Betaflight ile ilişki

Python programı, Betaflight firmware'i değildir; karta yüklenmez ve uçuş sistemiyle iletişim kurmaz. Betaflight kavramları ayrı dokümanda açıklanmıştır: [Betaflight genel bilgi](betaflight_genel_bilgi.md).
