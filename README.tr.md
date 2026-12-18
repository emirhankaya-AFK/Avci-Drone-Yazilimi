# Yönelim Laboratuvarı — Akademik görsel demonstrasyon

Bu dalda yer alan bağımsız web demonstrasyonu, örnek yönelim görünümlerini
gösterim sırası içinde canlandıran bir eğitim amaçlı sahne oynatıcıdır.

## Kullanım
1. Depoyu klonlayın veya `simulasyon/web/index.html` dosyasını indirin.
2. Dosyayı JavaScript etkin bir tarayıcıda açın. Sunucu, paket yükleme ve
   internet bağlantısı gerekmez.
3. Oynat, duraklat, önceki, sonraki ve sıfırla kontrollerini kullanın. Bir
   sahneyi doğrudan seçtiğinizde otomatik oynatma durur.
4. Sol/sağ ok ve boşluk tuşları görsel oynatıcı içindir. Dokunmatik
   kontroller de mevcuttur.

## Doğrulama
- Durum yönetimi: 14/14 otomatik mantık testi (sayfa içinde de çalıştırılır).
- Gömülü JavaScript ve olay işleyicileri: 10/10 taklit DOM testi.
- Gerçek tarayıcıda görsel inceleme ve fiziksel sistem doğrulaması bu sonuçlara dahil değildir.

Tüm görünümler sentetik, şematik ve ölçeksizdir. Uçuş dinamiği, gerçek
telemetri, uçuş kontrol komutu, hedef tespiti/takibi, motor veya donanım
entegrasyonu yoktur. Testler fiziksel uçuş başarımı ölçmez.

Ayrıntılar: [Web demonstrasyon belgesi](belgeler/web_simulasyon.md) ve
[akış diyagramı](belgeler/akis_diyagrami.md). Diğer bağımsız akademik veri
çalışmaları için mevcut [README](README.md) korunmuştur.

## STL model inceleme

Kullanıcı tarafından sağlanan altı parçayı yerel tarayıcıda incelemek için
[model inceleme ve ayar kaydını](belgeler/model-inceleme/README.md) açın.
Görseller ve Word raporu aynı klasördedir.
