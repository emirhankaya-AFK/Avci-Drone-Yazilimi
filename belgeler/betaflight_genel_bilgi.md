# Betaflight: akademik arayüz ve kavram kılavuzu

## 1. Betaflight ve uygulaması

Betaflight açık kaynak bir gömülü uçuş kontrol yazılımıdır. Betaflight App (eski adıyla Configurator), firmware'e ait bilgileri ve yapılandırma arayüzünü sunar. Python analiz uygulamamız ise ayrı bir bilgisayar programıdır.

## 2. Uygulamaya erişim

Resmî ürün ve uygulama sayfaları aşağıda verilmiştir. Bilgisayarda uygulamanın web arayüzü kullanılabilir. Arayüzü tanımak için donanım üzerinde herhangi bir yazma işlemi yapılması gerekmez.

- [Betaflight resmî sitesi](https://betaflight.com/)
- [Betaflight App belgeleri](https://betaflight.com/docs/wiki/app)

## 3. Firmware kavramı

Firmware, mikrodenetleyici üzerinde çalışan gömülü programdır. Donanım hedefi (target), kartın firmware ile ilişkili kimliğini ifade eder. Uygulama sürümü ile firmware sürümü aynı kavram değildir. Uyumluluk, kart üreticisinin bilgileriyle değerlendirilmelidir. Firmware Flasher, firmware yönetimine ayrılmış arayüz bölümüdür. Bu belgede karta yükleme işlemi gerçekleştirilmemekte ve özel firmware dağıtılmamaktadır.

## 4. Arayüz sözlüğü

Sekme isimleri ve kullanılabilirlik sürüme göre değişebilir.

| Sekme | Genel anlamı |
| --- | --- |
| Setup | Sistem durumunun görsel sunumu |
| Firmware Flasher | Firmware yönetimi |
| Ports | Haberleşme bağlantılarına ilişkin bilgiler |
| Configuration | Genel sistem özellikleri |
| Power & Battery | Güç ve batarya bilgileri |
| Receiver | Alıcı arayüzüne ilişkin bilgiler |
| Modes | Çalışma modu kavramları |
| Motors | Motorlara ilişkin arayüz |
| PID Tuning | Geri beslemeli kontrol parametreleri kavramı |
| GPS | Konumlandırma bilgileri |
| Sensors | Sensör bilgileri |
| Failsafe | Hata durumunda güvenlik yaklaşımı |
| OSD | Ekran üstü bilgi gösterimi |
| Blackbox | Kayıt ve günlük kavramı |
| CLI | Metinsel komut arayüzü |
| Backups | Yapılandırma arşivi kavramı |

## 5. Sürüm ve kayıt yönetimi

Akademik raporda yazılım sürümü, erişim tarihi, doküman kaynağı ve kullanılan donanımın doğrulanmış kimliği ayrı alanlarda belirtilmelidir. Bu depo henüz herhangi bir kart modeli, firmware hedefi veya donanım sürümünü doğrulamamıştır.

## 6. Güvenlik ve sınırlar

Operasyonel donanım yapılandırması, karta firmware yükleme, motor/servo ayarlama, kontrol kazançları, hedef takibi ve önleme işlevleri bu deponun kapsamına dahil değildir. Belge genel kavramsal tanıtımdır; uçuşa hazır olma veya donanım uyumluluğu iddiası taşımaz.

## 7. Kaynaklar

- [Betaflight App dokümantasyonu](https://betaflight.com/docs/wiki/app)
- [Yapılandırma kavramı](https://betaflight.com/docs/wiki/guides/current/Configuration)
- [Setup sekmesi](https://betaflight.com/docs/wiki/app/setup-tab)

Kaynak kontrol tarihi: 13 Aralık 2026.
