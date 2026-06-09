# Soğuk Zincir Lojistiği IoT Projesi - Görev Dağılımı ve Sorumluluklar

Bu proje, **Zeki Doğan Bayar** ve **Sarya Özbay** tarafından ortaklaşa geliştirilmiştir. Projenin yazılım geliştirme, ağ simülasyonu, yapılandırma ve test süreçleri aşağıdaki gibi planlanmış ve yürütülmüştür.

---

## Sorumluluk Matrisi

| Görev / Modül | Birincil Sorumlu | İkincil Sorumlu / Destek |
| :--- | :--- | :--- |
| Python IoT Simülatörü Geliştirme | Zeki Doğan Bayar | Sarya Özbay |
| Mosquitto Bridge Yapılandırması | Sarya Özbay | Zeki Doğan Bayar |
| Netualizer Lua Scripting | Sarya Özbay | Zeki Doğan Bayar |
| Hata Senaryoları ve LWT Testleri | Zeki Doğan Bayar | Sarya Özbay |
| Wireshark Protokol Analizi | Sarya Özbay | Zeki Doğan Bayar |
| LaTeX Raporlama ve Dokümantasyon | Ortak | Ortak |

---

## Detaylı Görev Dağılımı

### Zeki Doğan Bayar
* **Sanal IoT Cihazı (Python Simülatörü) Geliştirme:** Fiziksel donanım eksikliğini gidermek amacıyla, lojistik tırını simüle eden Python tabanlı sanal cihazın kodlanması.
* **JSON Veri Modellemesi:** Sıcaklık (`sicaklik_c`) ve konum (`enlem`, `boylam`) verilerinin dinamik olarak üretilip JSON formatında paketlenmesi.
* **API Uyumluluğu:** Sistem mimarisinin güncel `paho-mqtt` (v2.1.0) kütüphanesine uygun Callback API (VERSION2) standartlarında yapılandırılması.
* **Sistem Testleri ve LWT (Vasiyet) Entegrasyonu:** Yazılım kalite süreçleri doğrultusunda, bağlantı kopma senaryolarının (tırın şebeke dışı kalması) test edilmesi ve "Last Will and Testament" (LWT) mesaj mekanizmasının kurularak acil durum alarmlarının doğrulanması.
* **Raporlama:** Elde edilen verilerin ve terminal loglarının derlenerek akademik LaTeX raporunun iskeletinin oluşturulması.

### Sarya Özbay
* **Netualizer Ağ Simülasyonu Kurulumu:** Sanal MQTT broker için gerekli olan protokol yığınının (PHY, Ethernet, IP, TCP, MQTT) oluşturulması ve NT (Virtual Interface) bağlantısının sağlanması.
* **Özel Lua Script (MQTTBroker.lua) Yazımı:** Netualizer'ın standart örnek kodları yerine, ağ katmanını denetleyen, IP bağlantısını doğrulayan ve özel loglama (Soğuk Zincir Merkezi) yapan Lua tabanlı broker yönetim scriptinin sıfırdan geliştirilmesi.
* **Mosquitto Bridge (Köprü) Entegrasyonu:** Yerel makinede çalışan (127.0.0.1) Mosquitto broker'ı ile Netualizer üzerindeki sanal IP (192.168.21.19) arasında `lojistik/#` topic'leri için iki yönlü veri akışını sağlayan köprü yapılandırmasının ayarlanması.
* **Ağ Trafiği ve Wireshark Analizi:** Geliştirilen sistemin ağ katmanındaki davranışlarının Wireshark kullanılarak izlenmesi, MQTT Publish mesajlarının, JSON payload'larının ve LWT bayraklarının (flags) yakalanarak doğrulanması.