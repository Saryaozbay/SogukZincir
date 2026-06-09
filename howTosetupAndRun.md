# Soğuk Zincir Lojistiği IoT Projesi (Software-in-the-Loop Simülasyonu)

Bu proje, fiziksel donanım gerektirmeyen (Software-in-the-Loop) MQTT tabanlı Soğuk Zincir Lojistiği simülasyonudur. Sistem; Python tabanlı sanal bir IoT cihazı, Mosquitto köprüsü (bridge) ve Netualizer ağ simülasyon aracı kullanılarak geliştirilmiştir.

---

## 🛠 Sistem Gereksinimleri

* **Python:** 3.10 veya üzeri
* **Mosquitto MQTT Broker:** Yerel ağ yönlendirmeleri için (Ubuntu/Linux)
* **Netualizer:** Sanal ağ simülasyonu ve olay izleme (Events) aracı
* **Wireshark:** TCP/IP ve MQTT protokol yığını analizi için

---

## ⚙️ Kurulum Adımları

### 1. Python Bağımlılıklarının Kurulması
Sanal tır simülatörümüz, MQTT protokolünün güncel standartlarını kullanan `paho-mqtt` kütüphanesine ihtiyaç duyar:
```bash
pip install paho-mqtt
```

### 2. Mosquitto Bridge (Köprü) Yapılandırması
Yerel Mosquitto broker'ınızın, Netualizer üzerindeki sanal IP'ye veri aktarabilmesi için konfigürasyon dosyasını (`/etc/mosquitto/mosquitto.conf`) yönetici yetkisiyle açın ve en alta şu satırları ekleyin:
```text
connection netualizer_bridge
address 192.168.21.19:1883
topic lojistik/# both 0
```
Ayarların geçerli olması için servisi yeniden başlatın:
```bash
sudo systemctl restart mosquitto
```

### 3. Netualizer ve Lua Script Yapılandırması
1. Netualizer'ı başlatın ve örnek projelerden **MQTTBroker** şablonunu açın.
2. Ağ arayüzü (Network Interface) ayarlarından **`NT`** (`192.168.21.5`) seçeneğini işaretleyin.
3. Sağ taraftaki `Project Explorer` sekmesinden `MQTTBroker.lua` dosyasına çift tıklayın.
4. Dosya içeriğini tamamen silin ve projeye özel olarak yazılan, hata yakalama (error handling) özellikli **Soğuk Zincir Lojistik Merkezi Lua Script'ini** yapıştırıp kaydedin.

---

## 🚀 Çalıştırma ve Gözlem Adımları

Sistemi tam kapasiteyle izlemek için adımları sırasıyla uygulayın:

**1. Netualizer'ı Dinlemeye Alın:**
Netualizer arayüzünde `Run Suite` butonuna basarak sanal broker'ı başlatın. Çıktı ekranında sistemin yayında olduğuna dair logu teyit edin.

**2. Wireshark'ı Hazırlayın:**
Wireshark'ı açın, sanal bağlantının geçtiği ağ arayüzünü seçin ve filtre çubuğuna `mqtt` yazarak paketleri yakalamaya başlayın.

**3. Terminal Üzerinden Abone (Subscriber) Olun:**
Terminali açın ve lojistik ağındaki tüm sensör ve alarm verilerini canlı okumak için şu komutu girin:
```bash
mosquitto_sub -h 127.0.0.1 -t "lojistik/#" -v
```

**4. Sanal Tır Simülatörünü Başlatın:**
Farklı bir terminal sekmesinde Python simülatörünü çalıştırın:
```bash
python3 chain.py
```
*(Not: JSON formatındaki telemetri verilerinin her 3 saniyede bir terminalde aktığını, Netualizer Events paneline düştüğünü ve Wireshark üzerinden hexe dönüştürüldüğünü gözlemleyin.)*

---

## 💥 Hata Senaryosu: LWT (Vasiyet) Testi

Sistemin donanım veya şebeke kaynaklı anlık bağlantı kopmalarına karşı nasıl tepki verdiğini ve MQTT'nin QoS standartlarını test etmek için:

1. Python script'inin aktif olarak çalıştığı terminal sekmesine gidin.
2. Klavyeden **`Ctrl + C`** tuşlarına basarak betiği "aniden" durdurun (Tırın tünele girmesini/kaza yapmasını simüle eder).
3. `mosquitto_sub` ile dinleme yaptığınız terminalde ve Netualizer arayüzünde sistemin anında tetiklendiğini ve aşağıdaki acil durum mesajının yayınlandığını doğrulayın:
   > `CRITICAL ALARM: TIR ILE BAGLANTI KOPTU! (LWT)`