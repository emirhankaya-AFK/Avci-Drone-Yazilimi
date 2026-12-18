# Silahsız RC ders modeli — CAD ve fizik durumu

## Dosyadan çıkarılan geometri

`MidBody.stl` içinde kaynak X=172 düzleminde eş büyüklükte dört dairesel
yüzey bulundu. Bu yüzeylerin merkezleri kaynak koordinatlarında aşağıdadır.
Bunlar motor bölümlerine karşılık gelen aday yuva eksenlerini tanımlar;
motor numarası, kablolama veya doğrulanmış itki yönü tanımlamaz.

| Aday | X | Y | Z |
|---|---:|---:|---:|
| CAD_M1 | 172 | 105 | 0 |
| CAD_M2 | 172 | 0 | 105 |
| CAD_M3 | 172 | −105 | 0 |
| CAD_M4 | 172 | 0 | −105 |

Değerler STL kaynak birimindedir. Dosya birim bildirmediği için milimetre
oldukları henüz doğrulanmış sayılmaz. Geometrik eksen doğrultusu kaynak X
eksenidir; bir eksenin iki yönünden hangisinin gerçek itki yönü olduğunu
STL yüzey normalleri belirlemez. Yakındaki montaj yüzeyleri kaynak X=175
düzlemindedir. Kaynak özeti ve dosya hash değeri `cad_motor_geometrisi.json`
içinde saklanır.

## Mevcut fizik kodundaki uyuşmazlık

Eski kod dört adet 88 mm kollu Quad X motorunu varsayıyor ve torkları bu
yerleşime göre hesaplıyor. Bu yerleşim aday CAD eksenlerinden üretilmemiştir.
Kütle, ağırlık merkezi, atalet, motor–pervane itki eğrisi ve sürükleme girdileri
de gerçek montaj üzerinde doğrulanmış değildir. Dolayısıyla eski uçuş sonucu
modele uygun, doğrulanmış fizik simülasyonu olarak kullanılamaz.

## Hız verileri

Fizik sunucusunun durum vektöründen hesaplanan alanlar eklendi:

- `horizontal_speed_ms`: yatay hız büyüklüğü, m/s.
- `speed_3d_ms`: üç boyutlu hız büyüklüğü, m/s.
- `speed_3d_kmh`: üç boyutlu hız büyüklüğü, km/sa.
- `vspeed_ms`: işaretli dikey hız, m/s.

Eski `speed_ms` alanı yatay hız anlamını korur. Bu alanlar sunucunun fizik
durumundan hesaplanır; simülasyon modelinin doğru olduğunu tek başlarına
kanıtlamazlar. Sunucu `physical_model_status=unvalidated` ve
`motor_geometry_source=legacy_fixed_quad_x` durumunu bildirir.

Önceden üretilen Görev 2 MP4'ü hâlâ bir animasyondur. Yeni hız alanlarının
eklenmesi o videoyu fizik simülasyonuna dönüştürmez. Çalışan eski sunucu bu
inceleme sırasında yeniden başlatılmadı; alanlar kaynak kodunda hazırdır.

Gerçek montaja uygun modelin doğrulanması için kaynak uzunluk birimi,
tartılmış toplam kütle, ağırlık merkezi/atalet bilgileri ve kullanılan
motor–pervanenin itki verileri gereklidir. Mekanik ekipten henüz gelmeyen
bilgiler JSON kaydında boş bırakılmıştır.
