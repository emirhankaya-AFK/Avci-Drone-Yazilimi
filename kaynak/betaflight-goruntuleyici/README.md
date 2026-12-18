# Betaflight statik 3D görüntüleyici kaynakları

Bu klasör Setup ekranına eklenen statik görüntüleyicinin kaynaklarını içerir.

- `StaticModelViewer.vue` paneli ve sıfırlama düğmesini gösterir.
- `useStaticModelViewer.ts` Three.js sahnesini, GLTF yüklemesini, kamera ve görüntü kontrollerini yönetir.
- `viewer.css` görünüm kurallarını, `messages.en.json` arayüz metinlerini içerir.

Kaynaklar Vue 3, Three.js ve Betaflight'ın UiBox, UButton ve çeviri altyapısını kullanır. Model dosyası uygulamada `./resources/models/quad_x.gltf` adresinden yüklenir. Kaynakların bu klasörde bulunması tek başına çalıştırılabilir bir uygulama sağlamaz.

Panelde sürükleme görünümü döndürür, tekerlek yakınlaştırır. Sıfırlama düğmesi başlangıç kamerasına döner. Panel statiktir ve uçuş fiziği hesaplamaz.

## Açılış ekranı
`LandingViewerEntry.vue` görüntüleyiciyi donanım bağlantısı olmadan açıp kapatır. Bileşenler Betaflight içinde `src/components/tabs/` altına, composable ise `src/composables/setup/` altına yerleştirilir. Bu yerleşimde bileşenin composable import yolunu uygulamadaki dizin yapısına göre düzenleyin.

`landing-integration.patch` açılış ekranına giriş düğmesini ekler ve çevrimdışı önbellek bildiriminin ekranı kaplamasını önler. Yama Betaflight kaynak köküne uygulanır. Çeviri anahtarları `messages.en.json` içindedir.
