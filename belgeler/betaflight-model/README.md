# Betaflight içinde ders modeli ve sanal deneme

Altı STL parçası Betaflight App 2026.12.2 kaynak kopyasının Setup görünümüne eklendi. Yerel kopya, 9ed9a74d7091c3e2293f3f89437ae9cf1c62e28a commitinden oluşturuldu. Model ve yönelim deneme düğmeleri bu çalışma için eklenen değişikliklerdir. İnternetteki app.betaflight.com sürümüne dosya yüklenmedi.

## Hazır paketi açma

Linux paketindeki baslat.sh dosyasını çalıştırın. Tarayıcıda http://127.0.0.1:8090 adresi açılır. Paket Python 3 ile yerel sunucu başlatır ve Betaflight'ın derlenmiş uygulamasını gösterir. Dosyalar yerel olduğu için bu kullanımda internet gerekmez. Chrome ve WebGL desteği gerekir.

## Sanal bağlantıyı adım adım açma

1. İlk açılışta Options görünüyorsa buradan devam edin. Görünmüyorsa sol alttaki dişli simgesine basın ve Options seçin.
2. Enable Expert Mode anahtarını açın. Bu işlem ek seçenekleri görünür yapar.
3. Enable virtual connection mode anahtarını açın. Metric, koyu tema On ve UI Scale %100 bu kayıtta kullanılan görünüm tercihleridir.
4. Options penceresini kapatın. Sol üstte Connect yanındaki oka basın ve Virtual Mode (Experimental) seçin.
5. Açılan pencerede MSP: 1.48 profilini seçin ve Connect düğmesine basın. Bu seçim sanal kart arayüz profili içindir.
6. İlk açılışta uygulamanın çevrim dışı kullanıma hazır olduğunu bildiren pencere gelirse OK düğmesine basın.
7. Sol menüden Setup açın. Sol üstte Disconnect (Virtual), altta Virtual Mode yazısını kontrol edin. Üç boyutlu alanda ders modeli görünür.

![Sanal mod seçenekleri](gorseller/01-sanal-baglanti-ayarlari.png)

Şekil 1. Expert Mode ve sanal bağlantı seçenekleri.

![Sanal API profili](gorseller/02-sanal-profil.png)

Şekil 2. Sanal kartın API profilini seçme ekranı.

## Modelin yönelimini deneme

Setup içindeki Course model preview bölümünde aşağıdaki düğmeler bulunur. Değerler derece cinsindedir. Düğmeler yalnızca bağlı sanal kartın görüntülenen yönelimini değiştirir.

| Düğme | Roll, Pitch, Yaw | Ekrandaki karşılığı |
|---|---|---|
| Neutral | 0, 0, 0 | Nötr görünüm |
| Pitch +25° | 0, 25, 0 | Pitch göstergesi ve modelin eğimi değişir |
| Roll +20° | 20, 0, 0 | Roll göstergesi ve modelin yatışı değişir |
| Yaw +45° | 0, 0, 45 | Yaw göstergesi ve modelin yönü değişir |
| Perspective | 15, 25, 35 | Üç eksenin birlikte görüldüğü örnek görünüm |

Neutral bütün deneme açılarını sıfırlar. Betaflight'ın kendi Reset Z axis düğmesi ise yaw referansını değiştirir. Bu iki düğmenin işlevleri farklıdır.

![Ders modeli Setup içinde](gorseller/03-ders-modeli-setup.png)

Şekil 3. Altı parçalı model Betaflight Setup içinde. Göstergeler sentetik Roll 15°, Pitch 25°, Yaw 35° değerlerini gösteriyor.

## Ayar sekmelerinde çalışma sırası

Bu sıra, kart bağlandığında bilgileri hangi ekranda değerlendireceğimizi açıklar. Sanal örnekte görülen batarya, GPS, firmware ve kanal değerleri gerçek modele ait ölçüm olarak alınmaz.

| Ekran | Yapılacak işlem | Gerekli bilgi |
|---|---|---|
| Setup | Kart ve firmware kimliğini kaydet, yönelim ekranını kontrol et | Gerçek kart modeli, revizyon ve firmware |
| Ports | Bileşenlerin kullandığı seri bağlantıları incele | Kartın doğrulanmış bağlantı şeması ve kullanılan UART bağlantıları |
| Configuration | Kartın sunduğu genel seçenekleri incele | Araç düzeni ve kart üzerindeki sensör yönü |
| Receiver | Alıcı bağlantısı ve kanal göstergelerini kontrol et | Alıcı modeli, kullanılan protokol ve gerçek kumanda kanal eşlemesi |
| Modes | Add Range ile mod satırı aç, AUX kanalını ve etkin aralığı seç | Kumandadaki anahtarların kanal karşılığı |
| Power & Battery | Batarya bilgilerini ve ölçüm birimlerini kaydet | Gerçek batarya etiketi ve ölçülen değerler |
| Failsafe | Bağlantı kaybı davranışını değerlendirme kaydı oluştur | Gerçek alıcı ve uçuş kontrol sistemi davranışı |
| PID Tuning | Mevcut profilin yedeğini ve adını kaydet | Doğrulanmış araç verisi ve test kayıtları |

Kaynak Excel listesinde Mamba MK4 F722 ve ELRS alıcı yer alsa da gerçek kart revizyonu, firmware hedefi ve UART kablolaması doğrulanmadı. Bu nedenle belirli UART numarası, motor protokolü veya PID değeri atanmadı. Batarya satırındaki 1500/1600 mAh ve pervane satırındaki 5/5,5 inç uyuşmazlıkları da açık durumda.

![Receiver sanal ekran](gorseller/04-receiver-sanal.png)

Şekil 4. Receiver sekmesinin sanal arayüzü. Gerçek kumanda bağlantısı test edilmedi.

![Modes sanal ekran](gorseller/05-modes-sanal.png)

Şekil 5. Modes sekmesinin sanal arayüzü. Modele ait gerçek AUX eşlemesi henüz kaydedilmedi.

## Modelin eklenme yöntemi

Betaflight bu sürümde önizleme modellerini resources/models içindeki glTF dosyalarından yükler. STL parçaları tek bir glTF sahnesine dönüştürüldü. Altı parçanın 70.688 üçgeni korunur. Kaynak dosyalara ait SHA-256 değerleri model-kaydi.json içinde bulunur.

Sahne ekrana sığacak şekilde ölçeklenip merkezlendi. STL dosyaları birim tanımlamadığından bu ölçek bir fiziksel boyut iddiası taşımaz. Kaynak Y, eksi Z ve eksi X eksenleri görsel sahnenin X, Y ve Z eksenlerine eşlendi. Bu dönüşüm karta ait sensör hizalama ayarı olarak kaydedilmedi.

Sanal kartın varsayılan Quad X önizleme varlığı bu görselle değiştirildi. Gerçek araç için Quad X mixer uygunluğu doğrulanmış değildir. Motor konumları, itki yönleri veya kontrol karışımı bu görsel değişiklikten hesaplanmaz.

## Kaynaktan tekrar hazırlama

Kaynak depo Betaflight App 2026.12.2 etiketiyle alınır. Projemizde simulasyon/betaflight-model içindeki model_hazirla.py dönüştürme aracıdır. uygula.py görseli kopyalar ve betaflight-ders-modeli.patch yamasını uygular. hazirla.sh bu adımları Node.js 24.21 ve üzeri uyumlu 24.x sürümü ve npm 11.19 veya üzeri ile çalıştırır.

Depo kökünden örnek komut, bash simulasyon/betaflight-model/hazirla.sh ../betaflight-app şeklindedir. Derlenen uygulama Betaflight kaynak klasöründe src/dist altında oluşur. Yerel HTTP sunucusuyla açılmalıdır.

Hazır Linux paketinin kaynak klasöründe değişiklikleri içeren Betaflight kaynak arşivi bulunur. Betaflight kaynak kodu ve yaması GPL v3 veya sonrası kapsamında, lisans metniyle birlikte sağlanır. Dönüştürme araçları projemizin MIT lisansı kapsamındadır.

## Doğrulama ve mevcut sınır

Üretim derlemesi, TypeScript denetimi, değişen kaynaklar için ESLint ve altı birim testi çalıştırıldı. Tarayıcıda sanal bağlantı, doğru model dosyasının yüklenmesi, yönelim göstergeleri, Receiver/Modes sekmeleri ve nötr konuma dönüş kontrol edildi. Ayrıntılı sonuç dogrulama.json içindedir.

Bu sürüm modelin Betaflight içinde görüntülenmesini ve sentetik yönelim denemesini sağlar. Uçuş dinamiği simülasyonu henüz kurulmadı. Kendi modelimizle fizik tabanlı uçuş testi için toplam kütle, ağırlık merkezi, atalet değerleri, motor ve pervane itki verileri ile aerodinamik bilgiler gerekir. Bu bilgiler mevcut STL ve parça listesinden doğrulanamadı. Gerçek kumanda, motorlar ve fiziksel uçuş bu kayıtla test edilmiş sayılmaz.

## Kaynaklar

- [Betaflight App 2026.12.2 kaynak kodu](https://github.com/betaflight/betaflight-app/tree/2026.12.2), erişim 18 Aralık 2026.
- [Betaflight model yükleyicisi](https://github.com/betaflight/betaflight-app/blob/2026.12.2/src/js/model.ts), glTF kaynak yolu, erişim 18 Aralık 2026.
- [Betaflight uygulaması ve sanal mod](https://betaflight.com/app), erişim 18 Aralık 2026.
- [Betaflight SITL belgesi](https://betaflight.com/docs/development/SITL), uçuş simülasyonu katmanı hakkında genel kaynak, erişim 18 Aralık 2026.
