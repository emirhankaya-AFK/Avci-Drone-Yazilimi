# Yazılım doğrulama

Test paketi, veri okuma, veri doğrulama, istatistik, JSON/CSV raporu, SVG ve uçtan uca komut satırı çalışmasını kapsar.

```bash
python -m unittest discover -s testler -v
```

| Test grubu | Test metodu sayısı |
| --- | ---: |
| Veri okuma | 3 |
| Veri doğrulama | 4 |
| İstatistik | 2 |
| Raporlama ve uçtan uca | 4 |
| Sentetik yönelim hesabı | 3 |
| Toplam | 16 |

Alt testler ayrıca birden fazla geçersiz girdi senaryosunu denetler.

## Doğrulanmış çalışma — 13 Aralık 2026

| Ortam | Birim test adımı | Örnek uygulama adımı |
| --- | --- | --- |
| Python 3.10 | Başarılı | Başarılı |
| Python 3.12 | Başarılı | Başarılı |

Doğrulanan kaynak commit: `45b12c69d698f8d009e74e45eb519075866f5d57`.

[GitHub Actions çalışma kaydı #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/49154219851)

`main` dalındaki `b57dfd78` commit'i için [GitHub Actions çalışma kaydı #3](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/49154771246) Python 3.10 ve 3.12 üzerinde başarılıdır. Bu kayıt 13 testi kapsar. Yukarıdaki 16 testlik tablo, ayrıca eklenen sentetik yönelim modülünün güncel test paketini gösterir; bu sürümün GitHub Actions sonucu ilgili commit'ten kontrol edilmelidir.

Bu doğrulamalar yalnızca bilgisayar programlarına aittir; donanım veya uçuş testi değildir.

[GitHub Actions](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions)
