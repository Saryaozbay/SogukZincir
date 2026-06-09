import time
import json
import random
import paho.mqtt.client as mqtt

# Yerel Mosquitto Broker Ayarları
BROKER = "127.0.0.1"
PORT = 1883
TOPIC_TELEMETRY = "lojistik/tir1/telemetri"
TOPIC_STATUS = "lojistik/tir1/durum"

# 1. MQTT İstemcisini Oluştur (Sanal Tır)
# ÇÖZÜM BURADA: paho-mqtt 2.x sürümleri için Callback API versiyonunu (VERSION2) belirtiyoruz!
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "SanalTir_01")

# 2. LWT (Last Will and Testament) Ayarı - ÇOK ÖNEMLİ!
# Eğer cihaz beklenmedik şekilde koparsa, Broker bu mesajı otomatik yayınlar.
client.will_set(TOPIC_STATUS, payload="CRITICAL ALARM: TIR ILE BAGLANTI KOPTU! (LWT)", qos=1, retain=True)

# Broker'a bağlan
client.connect(BROKER, PORT, 60)
client.loop_start()

# Başlangıçta her şey yolunda mesajı gönder
client.publish(TOPIC_STATUS, payload="ONLINE: Tir Seyir Halinde", qos=1, retain=True)

# Başlangıç değerleri (Örn: İstanbul çıkışlı rota ve -18 derece soğutucu)
temp = -18.0
lat = 41.0082
lng = 28.9784

print("🚚 Soğuk Zincir Tırı Yola Çıktı! Telemetri verisi gönderiliyor...")
print("💡 DİKKAT: Cihazın aniden kopmasını (LWT'yi) simüle etmek için klavyeden Ctrl+C'ye basın!\n")

try:
    while True:
        # Verileri dinamik olarak değiştir
        temp += random.uniform(-0.4, 0.6)  # Soğutucuda hafif dalgalanmalar
        lat += random.uniform(0.0001, 0.0005) # İleri doğru hareket
        lng += random.uniform(0.0001, 0.0005)
        
        # Veri Paketi (JSON formatında)
        payload = {
            "sicaklik_c": round(temp, 2),
            "enlem": round(lat, 4),
            "boylam": round(lng, 4),
            "zaman_damgasi": time.strftime("%H:%M:%S")
        }
        
        # Veriyi yayınla
        client.publish(TOPIC_TELEMETRY, json.dumps(payload), qos=1)
        print(f"📡 Gönderilen Veri: {payload}")
        
        time.sleep(3) # 3 saniyede bir veri gönder
        
except KeyboardInterrupt:
    # Kullanıcı Ctrl+C yaptığında (veya script aniden çöktüğünde)
    print("\n💥 SİMÜLASYON: Tır tünele girdi! Bağlantı koptu.")
    # DİKKAT: Burada bilinçli olarak client.disconnect() ÇAĞIRMIYORUZ. 
    # Böylece broker (Mosquitto), cihazın "kibarca" ayrılmadığını anlar ve Vasiyet (LWT) mesajını devreye sokar.
