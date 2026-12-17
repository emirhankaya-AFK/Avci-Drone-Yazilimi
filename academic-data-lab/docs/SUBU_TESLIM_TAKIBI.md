# SUBÜ EEM Tasarımı — 2026–2027 güz dönemi teslim takibi

Kaynak: [14 Aralık 2026 tarihli bölüm duyurusu](https://eem.subu.edu.tr/duyuru/27513) ve [Bitirme/Tasarım yazım kuralları ve formları](https://eem.subu.edu.tr/bitirme-tasarim). Tarihler Türkiye saatidir; duyurunun güncellenmesi hâlinde yeniden kontrol edilmelidir.

## Resmî süreç

- 20 Aralık 2026, 17.00: ilk kitapçığı danışmana e-postayla iletme.
- 25 Aralık, 17.00: danışmanın inceleme dönüşü.
- 27 Aralık: öğrenci düzeltmelerini danışmana geri iletir (duyuruda saat belirtilmiyor).
- 28 Aralık, 17.00: danışman onaylı sürümü kontrol komisyonu üyesine iletme.
- 30 Aralık, 17.00: kontrol komisyonu geri bildirimi.
- 1 Ocak 2027, 17.00: düzeltilmiş sürümün kontrol komisyonuna iletilmesi.
- 5 Ocak, 17.00: uygun bulunan gruplara imzalı kontrol formu teslimi.
- 7 Ocak, 14.00–17.00: sergi ve jüri değerlendirmesi; poster hazırlığı önceden tamamlanır. Uygun değerlendirme formu sergide danışmana verilir.
- 9 Ocak, 17.00: nihai kitapçık danışmana e-posta ile iletilir; ZIP paket [resmî teslim formuna](https://docs.google.com/forms/d/e/1FAIpQLSfRifG07AowPUjSE5jYMPIQkbpcZQr5XpXgznOUlmZcIAQSIg/viewform) yüklenir.

## Teslim kontrol listesi

- [ ] Türkçe Özet ve hemen ardından aynı içeriğin İngilizce Summary çevirisi kitapçıkta kontrol edilir.
- [ ] Kaynakçada en az beş yabancı dilde bilimsel yayın ve karşılık gelen metin içi atıflar kontrol edilir. Yazılım kısmında önerilen beş doğrulanabilir yayın aşağıdadır.
- [ ] Fakültenin nihai kitapçık şablonu, yazım kuralları, uygulama esasları ve uygun değerlendirme/kontrol formu ile biçim karşılaştırması yapılır.
- [ ] Gerçek benzerlik raporu alınır: duyurudaki genel oran %30 altında ve/veya tek kaynak oranı %8 altında şartı kontrol edilir; hedef olarak iki sınırın da sağlanması gözetilir. Ölçülmeden oran beyan edilmez.
- [ ] Danışmana teslim ve danışman onayı belgelenir.
- [ ] Komisyon dönüşü, onaylı form, poster ve sergi hazırlığı belgelenir.
- [ ] Nihai ZIP içeriği (bölüm genel sayfasındaki PDF kitapçık, benzerlik raporu ve CV şartları dahil) danışmanla kontrol edilir. Kişisel belge, imzalı form ve benzerlik raporu halka açık depoya yüklenmez.
- [ ] Son sürüm danışmana ve resmî forma süresinde iletilir.

## Akademik yazılım kaynakları

Bu yayınlar Python kütüphanelerinin genel işlevleri için literatür niteliğindedir. Academic Data Lab yalnızca Python standart kütüphanesini kullanır; bu yayınlar fiziksel bir cihazı veya deney sonucunu doğrulamaz.

1. Harris ve diğerleri (2020), Array programming with NumPy. Nature 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2
2. McKinney (2010), Data Structures for Statistical Computing in Python. Proceedings of the 9th Python in Science Conference, 56–61. https://doi.org/10.25080/Majora-92bf1922-00a
3. Hunter (2007), Matplotlib: A 2D Graphics Environment. Computing in Science & Engineering 9(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
4. Virtanen ve diğerleri (2020), SciPy 1.0: fundamental algorithms for scientific computing in Python. Nature Methods 17, 261–272. https://doi.org/10.1038/s41592-019-0686-2
5. Kluyver ve diğerleri (2016), Jupyter Notebooks — a publishing format for reproducible computational workflows. https://doi.org/10.3233/978-1-61499-649-1-87

## Mevcut kanıtlar ve eksikler

- Bağımsız sentetik veri eğitim örneği: güncel yerel testler 26/26 başarılı; CI doğrulandı; gerçek laboratuvar ölçümü doğrulanmadı.
- Fiziksel sistem doğrulaması ve gerçek yapılandırma kayıtları mevcut değildir.
- Gerçek benzerlik oranı, danışman ve komisyon onayı, teslim, poster ve ZIP yüklemesi henüz doğrulanmadı.
- Bu liste izleme amaçlıdır; hiçbir teslim/onay işleminin tamamlandığını ileri sürmez.

## Yazılım bölümüyle sınırlı görev kapsamı

Bu çalışma kapsamında danışman onayı, gönderim, sergi ve komisyon işlemleri yürütülmez. Ekip tarafından ayrıca tamamlanır. Resmî EEM yazım kılavuzu üzerinde 12 punto, 1,5 satır aralığı, üç kademeli başlık, şekil/tablo atıfları ve köşeli parantezli kaynak düzeni kontrol edilmiştir. 18 Aralık 2026 tarihinde raporun A4 sayfa geometrisi, kenar boşlukları, ön sayfalar, sayfa numaraları ve şekil/tablo dizinleri düzenlenmiş; 100 sayfalık çıktı kontrol edilmiş ve Drive üzerindeki aynı belgeye kaydedilmiştir. Şekil 4.46 özgün en-boy oranına getirilmiş, 2. bölümdeki tekrarlı şekil numaraları sıralı hale getirilmiştir. Teknik metin değiştirilmemiştir. Raster görsellerdeki yazıların nominal punto boyutu ve resmî benzerlik raporu doğrulanamamıştır.


**CI kanıtı:** [GitHub Actions #1](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50150530650) — 26/26 bağımsız eğitim testi ve örnek çıktı üretimi başarılı (17 Aralık 2026, push koşumu).

**Güncel doğrulama (18 Aralık 2026):** Yerelde 26 bağımsız akademik test yeniden başarılı. Önceki [otomatik CI koşumu](https://github.com/emirhankaya-AFK/Avci-Drone-Yazilimi/actions/runs/50150960814) da başarılı. Bu testler fiziksel cihaz doğrulaması değildir.
