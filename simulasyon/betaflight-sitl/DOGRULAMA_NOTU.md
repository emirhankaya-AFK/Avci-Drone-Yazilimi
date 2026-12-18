# Görünüm ve uçuş modelinin mevcut durumu

18 Aralık 2026 güncellemesinde uçuş sahnesinin zemini yeşil yapıldı.
Yerel pencere başlatıcısı Betaflight koyu temasını seçer ve kendiliğinden
kalkış komutu göndermez. Uygulama yeniden derlenerek yerel pakete kopyalandı.

## Açık doğrulama sorunu

Mevcut fizik motoru standart Quad X motor yerleşimini varsayar. Ders modelinin
motor yerleşimi ve itki yönleri bu varsayımla doğrulanmış değildir. STL görseli
yüklenmiş olması fizik hesabının gerçek mekanik düzenle eşleştiğini göstermez.

Son kayıtta 2,5 m hover referansı verildiğinde örnek bir telemetri satırında
irtifa 3,91 m, yatay hız 35,47 m/s ve roll -136,72 derece görüldü.
Dolayısıyla kararlı hover ve modele uygun uçuş doğrulanamadı. Önceki rapordaki
genel başarılı uçuş ifadeleri bu kayıt için geçerli kabul edilmemelidir.

Kütle, atalet, itki profili ve motor yerleşimi geçici eğitim girdileridir.
Fizik döngüsünün 2 ms adımı hedef ayardır; ölçülmüş 500 Hz başarımı değildir.
USB kumanda bağlantısı bu oturumda test edilmedi.
