
## Yeni ürün, API veya MCP nasıl eklenir

1. **Yeni ürün:** `registry/seed.json` içinde ilgili tribe'ın `products` listesine bir satır ekle (kısa ad, ad, sahibi squad, NFR sınıfı, yaşam döngüsü). Repolar estate haritasından (`~/kaneo-pm-work/estate/copur-domain-map.csv`) ürün adına göre gelir.
2. **Yeni API:** Repoya OpenAPI, AsyncAPI ya da proto dosyasını koy; koddaki rotalar da otomatik bulunur. Servis yerelde çalışmaya başlayınca gateway rotası açmak için ürün kaydına bir hedef adresi eklenir (yol haritasında).
3. **Yeni MCP sunucusu:** `registry/seed.json` içindeki `mcpPorts` listesine squad ve port ekle, ürünün `squads` listesine squad'ı yaz.
4. Sonra tek komut: `tools/refresh.sh`. Bu sırayla Kaneo'yu okur, repoları tarar, kaydı kurar, `tools/validate.py` ile doğrular (kopya ürün, aynı repo iki üründe, aynı port, eksik alan, sır benzeri değer varsa durur), kataloğu ve Kong yapılandırmasını üretir ve Kong'u yeniden yükler.
5. Elle değiştirilebilen alanlar (NFR sınıfı, yaşam döngüsü, ortam) yeniden üretimde korunur.

## Aktif izleme

`tools/sync.mjs` her 30 dakikada bir (LaunchAgent `com.copur.api-registry-sync`) çalışır:
- Kayıttaki her MCP sunucusunun sağlığını ve araç listesini okur (yalnız okuma). Araç ya da sürüm değişirse, sunucu ölürse bildirir.
- Kayıtta olmayan ama çalışan MCP/API konteynerlerini bulur.
- Gateway'in durumunu ve upstream sağlığını okur, gateway üzerinden bir yetkili okuma yapar.
- Kaneo'daki ürün ve domain kartlarını kayıtla karşılaştırır (workspace başına 2–3 sıralı istek).
- Raporu `reports/sync-latest.md` dosyasına, canlı durumu `catalog/status.json` dosyasına yazar.
- Bir workspace'te bulgular **değiştiğinde** ve boş değilse, o workspace'in yerel ortam kartına **tek** yorum yazar.

## Geliştirici portalı yol haritası

1. **Şimdi hazır:** `catalog/catalog-info.yaml` Backstage'e doğrudan eklenebilir (Domain = tribe, System = ürün, Component = repo, API = spec/rota/MCP, Resource = ortak platform bağımlılığı, Group = tribe/squad). `catalog/catalog.json` ve `/registry` API'si özel bir portal için hazır.
2. **Sonraki adım:** Yerel Backstage (açık kaynak, ücretsiz) kurulumu `apigw-portal` adıyla; katalog bu depodan okunur. Kong'un kendi Dev Portal'ı lisans istediği için kullanılmayacak.
3. Kod rotalarından gerçek OpenAPI dosyası üretmek (springdoc, FastAPI şeması), ürünlerin servisleri yerelde çalışınca gateway'de ürün API rotalarını açmak.
4. Portalda "anahtar iste" akışı: Kaneo kartı ile onaylı tüketici oluşturma (anahtar yalnız sahibine gösterilir).
5. Kaneo kart bağlantılarını portalda tıklanabilir yapmak, sağlık ve metrikleri (Prometheus) ürün sayfasında göstermek.

## Teknik riskler

- **Taramanın sınırı:** API'ler ve entegrasyonlar kod deseni ile bulunuyor. Bazı rotalar (dinamik yollar, başka çatılar) kaçabilir; bazı bulgular örnek veya doküman kaynaklı olabilir. Kesin olmayanlar "unknown" olarak işaretli.
- **Ürün API'leri henüz gateway'den geçmiyor:** Ürün servisleri yerelde çalışmadığı için şimdilik yalnız kayıt API'si ve MCP sunucuları yönlendiriliyor. Diğer API'ler katalogda "not-routed" olarak duruyor.
- **MCP araçlarının gücü:** Ajan MCP sunucuları Kaneo'ya yazabilen araçlar taşıyor. Gateway silme araçlarını her yerde, yazma araçlarını kritik ürünlerde engelliyor; ancak ajanlar doğrudan portlarından (7100–7123) gateway'i atlayabilir. Doğrudan portları kapatmak ajan kurulumunu değiştirmeyi gerektirir, bu yapılmadı.
- **Anahtarlar düz dosyada:** DB'siz Kong'da anahtarlar yapılandırma dosyasında durmak zorunda. Dosya git dışında ve yalnız sahibi okuyabilir; dışa açılırsa bir kasa (ör. ortam değişkeni kasası) kullanılmalı.
- **Tek düğüm, yerel oran sınırı:** Oran sınırı sayaçları Kong yeniden başlayınca sıfırlanır.
- **Dependency grafiği:** Estate envanterindeki atıflardan çıkarıldı; "yalnız doküman atfı" kenarları gerçek çağrı olmayabilir.
- **Kong OSS sürümü:** 3.9 son resmi OSS imajı; güvenlik yamaları için ileride OSS kaynak derlemesi ya da başka açık kaynak gateway değerlendirilmeli.
