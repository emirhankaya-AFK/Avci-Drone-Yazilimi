# Görsel oynatıcı — Durum akışı

```mermaid
flowchart TD
    A[Sayfa açılır] --> B[Hazır: ilk sahne]
    B -->|Oynat| C[Oynatılıyor]
    C --> D{Geçerli zamanlayıcı olayı?}
    D -->|Hayır| C
    D -->|Evet| E[Bir sonraki görsel sahne]
    E --> F{Son sahne?}
    F -->|Hayır| C
    F -->|Evet| G[Tamamlandı]
    C -->|Duraklat| H[Duraklatıldı]
    C -->|Sahne seç| I[İnceleme]
    B -->|Sahne seç| I
    H -->|Oynat| C
    I -->|Oynat| C
    G -->|Oynat| C
    C -->|Sıfırla| B
    H -->|Sıfırla| B
    I -->|Sıfırla| B
    G -->|Sıfırla| B
```

Sahne seçme, duraklatma ve sıfırlama eski zamanlayıcı neslini
geçersiz kılar. Bu yalnızca görsel sunum akışıdır, uçuş akışı değildir.
