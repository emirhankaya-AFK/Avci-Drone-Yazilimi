# Betaflight arayüzü ve uygulama ayarları

18 Aralık 2026 tarihinde resmî Betaflight App 2026.12.2 web uygulaması Chrome üzerinde açıldı. Bu kayıttaki görseller doğrudan https://app.betaflight.com/ adresindeki resmî web uygulamasından alındı. Kayıt kullanıcının isteği doğrultusunda uçuş kartı bağlanmadan hazırlandı.

## Açılış ve kaydedilen tercihler

Betaflight web uygulamasını Chrome ile açın. Sol alt köşedeki dişli simgesinden Options penceresine ulaşılır. Aşağıdaki tercihler sunum için oluşturulan yerel tarayıcı profilinde kaydedildi.

| Seçenek | Kaydedilen değer | Açıklama |
|---|---|---|
| Display units | Metric | Arayüzde metrik birimleri seçer |
| Enable dark theme | On | Koyu görünümü etkinleştirir |
| UI Scale | 100% | Arayüz ölçeğini yüzde 100 yapar |
| Color Theme | Yellow (default) | Uygulamanın sarı vurgu rengi korunur |

Bu seçenekler uygulamanın görünüm ve birim tercihleridir. Uçuş kartının yapılandırması olarak değerlendirilmezler. Bu tercihler rapor çekiminde kullanılan Chrome profilinde saklanır.

## Bağlantı durumu

Çekim sırasında bilgisayarda /dev/ttyACM veya /dev/ttyUSB türünde bir uçuş kartı bağlantısı görünmedi. Bağlantı menüsünün açılması kaydedildi. Connect düğmesinin görünmesi kartla bağlantı kurulduğunu göstermez.

Kart bağlantısı ve kartın firmware bilgisi doğrulanmadığı için Setup, Ports, Receiver, Modes ve diğer karta bağlı sekmelerin bu projeye ait değerleri kaydedilmedi. Bu kayıt yalnızca o anda erişilebilen resmî uygulama ekranlarını açıklar.

## Karşılama ekranı

![Betaflight Welcome](gorseller/01-welcome.png)

Şekil 1. Resmî Betaflight App karşılama ekranı. Sol menü ve sürüm bilgisi uygulamanın kendi arayüzüne aittir.

## Uygulama seçenekleri

![Betaflight Options](gorseller/02-options.png)

Şekil 2. Options penceresi. Metric, On ve %100 değerleri görünüm tercihlerinin kaydıdır.

## Bağlantı menüsü

![Betaflight bağlantı menüsü](gorseller/03-connection.png)

Şekil 3. Resmî uygulamanın bağlantı menüsü. Bu görüntüde gerçek uçuş kartı oturumu gösterilmez.

## Dokümantasyon ekranı

![Betaflight Documentation and Support](gorseller/04-documentation.png)

Şekil 4. Uygulama içindeki Documentation & Support ekranı.

## Dosyalar ve kontrol kaydı

Görseller yeniden çizilmedi. Doğrudan tarayıcı ekran görüntüleri olarak PNG biçiminde kaydedildi. Çekim tarihi, adres, görüntü boyutu ve tercihler kayit.json dosyasında yer alır. Word raporu aynı açıklamaları ve dört görseli içerir. Kaynak proje dosyaları bu rapor için Betaflight içine aktarılmadı.

## Resmî kaynaklar

- [Betaflight App kullanım belgesi](https://betaflight.com/docs/wiki/app), erişim 18 Aralık 2026.
- [Betaflight App](https://app.betaflight.com/), görüntülerin alındığı uygulama, erişim 18 Aralık 2026.
- [Betaflight indirmeleri](https://downloads.betaflight.com/), erişim 18 Aralık 2026.

## Ders modeliyle sanal deneme

[Modelin Betaflight Setup ekranına eklenmesi ve sanal bağlantı adımları](../betaflight-model/README.md) ayrı kılavuzdadır.
