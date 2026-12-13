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
| Toplam | 13 |

Alt testler ayrıca birden fazla geçersiz girdi senaryosunu denetler.

## Doğrulanmış çalışma — 13 Aralık 2026

| Ortam | Birim test adımı | Örnek uygulama adımı |
| --- | --- | --- |
| Python 3.10 | Başarılı | Başarılı |
| Python 3.12 | Başarılı | Başarılı |

Doğrulanan kaynak commit: `45b12c69d698f8d009e74e45eb519075866f5d57`.

[GitHub Actions çalışma kaydı #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/49154219851)

`main` dalındaki sonraki `4c163c8a` commit'i için [GitHub Actions çalışma kaydı #2](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/49154270844) de Python 3.10 ve 3.12 üzerinde başarılıdır. Geçici klasör temizliği için bir ek test yazılmıştır; yeni commit'in CI sonucu ayrıca kontrol edilmelidir.

Bu doğrulama yalnızca çevrim dışı laboratuvar analiz programına aittir; donanım veya uçuş testi değildir.

[GitHub Actions](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions)
