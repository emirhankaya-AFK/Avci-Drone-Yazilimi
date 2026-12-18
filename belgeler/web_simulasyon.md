# Yönelim Laboratuvarı — Tasarım ve doğrulama

## Kapsam
Bağımsız, çevrim dışı, ölçeksiz görsel sahne oynatıcı. Tarayıcı içi
sunum gerekçesiyle özgün ve duyarlı bir arayüz kullanır. Betaflight
Configurator'ın birebir kopyası veya entegrasyonu değildir.
Hareketler yalnız CSS görsel dönüşümüdür; fiziksel uçuş modeli değildir.

## Mimari
- Tek HTML dosyası; harici JavaScript, CSS ve veri kaynağı yoktur.
- `makeDemoCore` saf durum geçişleri, sabit sahneler ve izole testler.
- `dispatch` geçerli olayları işler ve arayüzü yeniler.
- Her geçerli geçiş bir nesil kimliği üretir. Önceki zamanlayıcı iptal
  edilir; eski geri çağırmalar ayrıca nesil karşılaştırmasıyla etkisizdir.
- Görsel inceleme, oynatma, duraklatma ve sıfırlama sahne durumundan
  ayrıştırılmıştır. Olay günlüğü en fazla 30 kayıt gösterir.
- Klavye ve dokunmatik butonlar yalnız sunum navigasyonu yapar.
- Erişilebilirlik için anlamlı butonlar, durum etiketi, odak göstergesi
  ve azaltılmış hareket tercihi kullanılır.

## 18 Aralık 2026 — Doğrulama kaydı
Aşağıdaki sonuçlar bu sürümde çalıştırılmış JavaScript mantık ve
taklit DOM kontrolleridir. Gerçek tarayıcıda CSS yerleşimi veya donanım
testi olarak değerlendirilmemelidir.

### Saf mantık: 14/14
- [x] Başlangıç durumu
- [x] Oynatma başlar
- [x] Zamanlayıcı bir sahne ilerletir
- [x] Duraklatma sahneyi korur
- [x] Eski zamanlayıcı duraklatma sonrası etkisiz
- [x] Elle seçim oynatmayı iptal eder
- [x] Sıfırlama tüm görsel durumu temizler
- [x] Sıfırlama eski zamanlayıcıyı geçersiz kılar
- [x] Geçersiz sahne reddedilir
- [x] Önceki/sonraki sınırları korunur
- [x] Dizi son sahnede tamamlanır
- [x] Tamamlanan dizi yeniden başlatılır
- [x] Olay geçmişi sınırlı
- [x] Testler gerçek arayüz durumunu değiştirmez

### Gömülü script / taklit DOM: 10/10
- [x] Sayfa başlatma
- [x] Test paneli
- [x] Tüm sahne seçimleri üretildi
- [x] Oynatma butonu tek zamanlayıcı
- [x] Zamanlayıcı sahne ve görseli değiştirir
- [x] Eski callback inceleme modunu değiştiremez
- [x] Duraklatma zamanlayıcıyı kaldırır
- [x] Sıfırla arayüz ve geçmişi temizler
- [x] Klavye olay işleyicisi
- [x] Sayfa kapandığında zamanlayıcı temizliği

### Kalan görsel kabul kontrolü
Gerçek tarayıcıda geniş/dar ekran yerleşimi, klavye odağı, dokunmatik
giriş, düşük hareket tercihi ve çevrim dışı açılışın görsel kontrolü.
Bu aşama henüz uygulanmış değildir.
Mevcut Python kodu ve testleri bu web modülü tarafından değiştirilmez;
bu çalışma sırasında Python testleri yeniden çalıştırılmamıştır.

## Kapsam dışı
Gerçek uçuş kontrolü, sensör ölçümü, motor çıkışı, fizik modellemesi,
donanım iletişimi, hedef tespiti/takibi ve operasyonel yapılandırma.

## 18 Aralık 2026 — GitHub Actions doğrulaması

Test edilen commit: `450cc690fd02498da0e7888334932ec413f1672a`

- Push olayının doğal olarak tetiklediği [Visual demo checks](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50297386442): başarılı.
- `node --test simulasyon/web/test-demo.cjs`: 13/13 dış test, 0 hata.
- Google Chrome headless 159.0.8154.58: sayfa açılışı ve 14/14 gömülü test metni doğrulandı.
- 1280×900 ve 390×844 ekran görüntüsü oluşturma adımları başarılı; `visual-demo` adlı arşivde HTML, render çıktısı ve iki ekran görüntüsü bulunur. Arşiv 14 gün süreyle saklanır.
- Mevcut [Python testleri](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50297386440): Python 3.10 ve 3.12 üzerinde ayrı ayrı 16/16 başarılı; mevcut iş akışına veya Python koduna değişiklik yapılmamıştır.

Headless tarayıcıda açılış ve görüntü üretimi, gerçek cihazda etkileşim veya gözle yerleşim kabulünün yerine geçmez. PC kontrolü ve akademik görsel referansların kaydedilmesi için [görsel kabul kaydı](web_kabul_kaydi.md) henüz doldurulmamıştır. Bu doğrulama fiziksel uçuş ya da donanım testi değildir.

Yerel, bağımsız web testi için Node.js ile:
```sh
node --test simulasyon/web/test-demo.cjs
```
