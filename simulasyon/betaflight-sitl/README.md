# Avcı Drone — Betaflight SITL Canlı 3D Uçuş Simülasyonu

Bu modül, **6 parçalı Avcı Drone STL modelini** (`NoseCone`, `FrontBody`, `Hatch`, `CarbonFrame`, `MidBody`, `TailCone`) doğrudan **Betaflight App (2026.12.2)** arayüzünün içinde **gerçek derlenmiş Betaflight C Firmware (`betaflight_SITL.elf`)** uçuş kontrolcüsüyle uçurur.

## 1. Tek Komutla Başlatma

```bash
bash simulasyon/betaflight-sitl/ucusu_baslat.sh
```

Bu komut:
1. **Gerçek Betaflight SITL Firmware (`betaflight_SITL.elf`)** sürecini Avcı Drone EEPROM ayarlarıyla (`RX_UDP`, `GPS`, `TELEMETRY`, `AETR1234`, `AUX1=ARM`, `AUX2=ANGLE/HORIZON/ACRO`) başlatır.
2. **500 Hz 6-DOF Fizik Motorunu** (`UDP 9002 / 9003 / 9004`) çalıştırır.
3. **Resmî MSP WebSocket Köprüsünü** (`ws://127.0.0.1:6761` ↔ `tcp://127.0.0.1:5761`) açar.
4. **Betaflight App (`http://127.0.0.1:8090`)** penceresini açıp doğrudan canlı `Betaflight SITL` uçuş kontrolcüsüne bağlar.

## 2. Kumanda ve Kontrol Yöntemleri

- **RadioMaster Pocket ELRS (USB Joystick):** Kumandayı USB kablosuyla takıp *USB Joystick (HID)* seçtiğinizde tarayıcı Gamepad API üzerinden otomatik algılanır (`AETR`).
- **Tek Tık Otonom Testler:** Betaflight *Setup* sekmesindeki uçuş panelinden **ARM & Kalkış (2.5m Hover)**, **Avcı Halka Devriyesi** ve **Yumuşak İniş & Disarm** düğmeleriyle tek tıkla uçurabilirsiniz.
- **Klavye:** `Space` (ARM/DISARM), `W/S` (Gaz), `A/D` (Yaw), `Ok Tuşları` (Pitch/Roll), `1/2/3` (`ANGLE` / `HORIZON` / `ACRO`), `C` (Takip / FPV / Kule Kamerası), `R` (Piste Sıfırla).
- **Ekranda Çift Sanal Kol:** Fare veya dokunmatik ekranla sol (`Gaz/Yaw`) ve sağ (`Pitch/Roll`) çubukları sürükleyebilirsiniz.

## 3. Kütle ve İtki Verileri (Doğrulanmış vs. Geçici Eğitim Parametreleri)

### Doğrulanmış Parça Listesi (`420.2 g`)
| Bileşen | Model | Kütle |
|---|---|---|
| Uçuş Kontrolcüsü + ESC | Mamba MK4 F722 FC + 55A 128K ESC (ICM42688P) | `15.0 g` |
| Batarya | Tattu R-Line V6 1600mAh 6S 160C LiPo | `240.0 g` |
| Motorlar (4×) | AxisFlying AE2306.5 V2 6S (`33.7 g` × 4) | `134.8 g` |
| Pervaneler (4×) | HQProp 5×5V1S 5 inç çift bıçaklı (`~4.2 g` × 4) | `16.8 g` |
| GPS + Pusula | Mamba GPS M10 Pro | `7.5 g` |
| FPV Kamera | 5.8 GHz FPV Kamera | `3.9 g` |
| Alıcı | RadioMaster RP1 V2 ELRS 2.4GHz | `2.2 g` |

### 6 Kapalı STL Parçası Hacim Ölçümü (`425.03 cm³`)
- `CarbonFrame.stl`: `31.90 cm³`
- `FrontBody.stl`: `67.05 cm³`
- `Hatch.stl`: `7.67 cm³`
- `MidBody.stl`: `282.66 cm³`
- `NoseCone.stl`: `24.51 cm³`
- `TailCone.stl`: `11.24 cm³`

> **Not:** Mekanik üretim malzemesi ve doluluk oranı kesinleşene kadar şasi karbon fiber (`1.55 g/cm³`) ve gövde parçaları %35 etkin yoğunluklu 3D baskı (`0.45 g/cm³`) varsayılarak geçici gövde kütlesi **`226.4 g`** (toplam kalkış kütlesi **`646.6 g`**) olarak ayrı tutulmuştur; arayüzden canlı değiştirilebilir.
