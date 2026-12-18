# Betaflight statik 3D görüntüleyici kaynakları

Bu klasör Setup ekranına eklenen statik görüntüleyicinin kaynaklarını içerir.

- `StaticModelViewer.vue` paneli ve sıfırlama düğmesini gösterir.
- `useStaticModelViewer.ts` Three.js sahnesini, GLTF yüklemesini, kamera ve görüntü kontrollerini yönetir.
- `viewer.css` görünüm kurallarını, `messages.en.json` arayüz metinlerini içerir.

Kaynaklar Vue 3, Three.js ve Betaflight'ın UiBox, UButton ve çeviri altyapısını kullanır. Model dosyası uygulamada `./resources/models/quad_x.gltf` adresinden yüklenir. Kaynakların bu klasörde bulunması tek başına çalıştırılabilir bir uygulama sağlamaz.

Panelde sürükleme görünümü döndürür, tekerlek yakınlaştırır. Sıfırlama düğmesi başlangıç kamerasına döner. Panel statiktir ve uçuş fiziği hesaplamaz.
