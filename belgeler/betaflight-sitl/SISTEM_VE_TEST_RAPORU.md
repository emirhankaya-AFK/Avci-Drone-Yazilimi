# Sistem ve test raporu

## 1. Kapsam
Ders projesinin Betaflight arayüzü ve statik CAD görüntüleyicisi incelendi. Bu rapor fiziksel uçuş doğrulaması içermez.

## 2. Sistem nasıl çalışır?
Betaflight arayüzündeki Setup paneli GLTF modelini Three.js ile yükler. Görünüm için kamera, ışık, yeşil zemin ve döndürme kontrolleri oluşturulur. Model görüntüleyicisi uçuş sunucusuna bağlanmadan çalışabilecek şekilde ayrıdır. Kaynaklar `kaynak/betaflight-goruntuleyici/` klasöründedir.

## 3. Arayüz
Koyu arka plan, yeşil zemin ve 30° aşağı bakan başlangıç kamerası bulunur. Kullanıcı modeli döndürebilir, yakınlaştırabilir ve kamerayı sıfırlayabilir. Gösterim ölçeği fiziksel ölçüm için kullanılmaz.

## 4. Doğrulama
Vite derlemesi ve TypeScript kontrolü başarıyla tamamlandı. Betaflight sanal oturumunda görüntüleyici açıldı ve tarayıcı testi sırasında sayfa hatası kaydedilmedi. Bu kontroller uçuş performansını doğrulamaz.

## 5. Simülasyon sonuçları
| Kontrol | Sonuç |
|---|---|
| Arayüz derlemesi | Başarılı |
| TypeScript kontrolü | Başarılı |
| Statik görüntüleyici açılışı | Başarılı, sanal oturumda |
| Modele uygun fizik doğrulaması | Tamamlanmadı |
| Doğrulanmış uçuş hızı | Mevcut değil |

Mevcut fizik modeli ile CAD yerleşiminin uyumu doğrulanmamıştır. Kütle, ağırlık merkezi, atalet ve itki girdilerinin bir kısmı doğrulanmamıştır. Önceki görsel animasyon ölçülmüş uçuş sonucu olarak kullanılamaz.

## Video
Video daha sonra `belgeler/betaflight-sitl/video/` altında belgelenecektir. Kayıt eklendiğinde kapsamı ve doğrulama durumu belirtilecektir.

## Arayüz düzeltmesi
Görüntüleyici açılış ekranından donanım bağlantısı olmadan açılabilir. Çevrimdışı önbellek bildirimi artık otomatik olarak modal pencere açmaz. Tarayıcıda açma, sıfırlama ve kapatma akışı başarıyla kontrol edildi. Bu değişiklikler fizik modelini değiştirmez.
