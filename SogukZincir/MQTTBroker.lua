--[[
=====================================================================
PROJE: Soğuk Zincir Lojistiği MQTT Merkez Broker
GELİŞTİRİCİ: IoT Ağ Simülasyonu
AÇIKLAMA: Bu script, Netualizer üzerindeki sanal IP katmanını 
          başlatır ve hareket halindeki tırlardan gelecek olan 
          MQTT telemetri verileri ile LWT (Vasiyet) mesajlarını 
          dinlemek için gerekli altyapıyı ayağa kaldırır.
=====================================================================
]]

function main(s)
    -- Konsolu temizle ve temiz bir başlangıç yap
    clearOutput();
    print("[SİSTEM] Soğuk Zincir Lojistik Merkezi Başlatılıyor...");

    -- IP katmanının ayağa kalkmasını (up) bekle
    print("[AĞ] IP arayüzü kontrol ediliyor...");
    waitForIpUp(ip);
    print("[AĞ] IP arayüzü aktif edildi.");

    -- Broker'ın dinleyeceği IP adresi ve Port numarasını al
    local address = getIpAddress(ip);
    local port = getUdpPort(tcp);

    -- Hata Kontrolü: Eğer IP geçerli değilse simülasyonu durdur
    if address == nil or address == "0.0.0.0" then
        print("[HATA] Geçerli bir ağ arayüzü (IP) bulunamadı!");
        print("[ÇÖZÜM] Lütfen sanal arayüzün (NT) seçili olduğundan emin olun.");
        return;
    end

    -- Başarılı kurulum durumunu özel bir formatta ekrana bas
    print("=================================================================");
    print(string.format("[MQTT BROKER] Soğuk Zincir Broker'ı %s:%d üzerinden YAYINDA.", address, port));
    print("[DURUM] Tırlardan gelecek 'lojistik/#' logları bekleniyor...");
    print("=================================================================");
end
