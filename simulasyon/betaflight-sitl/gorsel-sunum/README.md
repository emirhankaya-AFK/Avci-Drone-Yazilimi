# Betaflight içinde görsel sunum kaydı

Bu klasördeki betikler yalnızca sunum animasyonu oluşturur. Konum ve duruş
verileri sentetiktir. Uçuş kontrolü, motor komutu, gerçek güç/itki hesabı veya
doğrulanmış görev yürütmesi sağlamaz. Altı özgün STL parçası korunur; dört
turuncu silindir sadece motorları görünür kılan temsili işaretlerdir.

Yerel Betaflight uygulaması çalışırken, Python Playwright paketi, onun video
kayıt bağımlılığı, Google Chrome ve FFmpeg bulunan Linux ortamında:

```bash
python3 sunumu_kaydet.py --output /tmp/gorev1
python3 gorev2_sunumu_kaydet.py --output /tmp/gorev2
```

Varsayılan uygulama adresi `http://127.0.0.1:8090` olur. Başka adres için
`--url` kullanılır. Görsel duruş verileri tarayıcıdaki sunum bağlantısında
üretilir; gerçek veya sanal motorlara bu betiklerden RC/PWM komutu gitmez.
Uygulamanın normal MSP bağlantısı arayüzü açmak için kullanılır.

Görev 1'in kaynak senaryosu kullanıcının güncellemesiyle 10 m görsel yükselme
ve alçalma içerir. Önceki 2,5 m videosu eski sürümdür. Görev 2'nin aşamaları
[GOREV_2.md](GOREV_2.md) içinde açıklanmıştır.

Kamera 30 derece aşağı bakar. Yeşil zemin ve koyu tema kullanılır. Görsel
sunum sorgusunda çevrim dışı kullanım bildirimi kayıt alanını örtmez.

Modelin fiziksel motor konumları, itki yönleri, atalet ve gerçek kütleleri
henüz doğrulanmadığından bu çıktı uçuşa hazır yapılandırma sayılmaz.
