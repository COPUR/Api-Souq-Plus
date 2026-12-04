# API ve MCP Kayıt Deposu + Kong Gateway

Bu depo, Kaneo'daki 5 tribe'ın (workspace) her ürünü için **hangi API'lerin, hangi entegrasyonların ve hangi MCP sunucularının** olduğunu tek yerde tutar. Önündeki ücretsiz **Kong Gateway** (OSS sürümü, lisans yok) bu kayıttan beslenir ve güvenlik, oran sınırı, izleme gibi işlevsel olmayan gereksinimleri (NFR) uygular. İleride geliştirici portalı bu depodan beslenecek.

## Kısaca nerede ne var

| Ne | Adres / dosya |
|---|---|
| Gateway (API ve MCP trafiği) | `http://127.0.0.1:8800` |
| Gateway durumu | `http://127.0.0.1:8802/status` |
| Prometheus metrikleri | `http://127.0.0.1:8802/metrics` |
| Kong yönetim API'si | Kapalı (dışarı açılmadı) |
| Ürün kayıtları (elle düzenlenir) | `registry/products/*.json`, `registry/tribes/*.json` |
| NFR sınıfları | `nfr-classes/classes.json` (kritik, standart, deneysel) |
| Şema ve doğrulama | `schema/product.schema.json`, `tools/validate.py` |
| Portal kataloğu | `catalog/catalog.json`, `catalog/catalog-info.yaml` (Backstage uyumlu) |
| Ürün ayrıntıları | `docs/products/<ürün>.md` |
| Bağımlılık grafiği | `docs/dependency-graph.md` |
| Canlı izleme raporu | `reports/sync-latest.md` (30 dakikada bir) |
| Kong yapılandırması | `gateway/kong.template.yml` (anahtarsız), gerçek dosya `gateway/generated/kong.yml` (git dışı) |
| Tüketici anahtarları | `.secrets/consumers.json` (git dışı, yalnız sahibi okuyabilir) |

## Nasıl kullanılır

Her istek `apikey` başlığı ister. Anahtarlar `.secrets/consumers.json` dosyasındadır; her squad'ın, her tribe'ın CI/CD ajanının, bir "portal-okuma" ve bir "izleme" hesabının kendi anahtarı vardır.

```bash
KEY=$(python3 -c "import json;print(json.load(open('.secrets/consumers.json'))['portal-readonly'])")
curl -H "apikey: $KEY" http://127.0.0.1:8800/registry               # ürün listesi
curl -H "apikey: $KEY" http://127.0.0.1:8800/registry/elms          # bir ürünün kaydı
curl -H "apikey: $KEY" -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' http://127.0.0.1:8800/mcp/elms   # MCP araç listesi
```

Kayıt API'si: `/registry`, `/registry/<ürün>`, `/registry/_catalog` (tam katalog, yalnız portal ve izleme).
MCP: `/mcp/<squad>` (ör. `/mcp/fbx`, `/mcp/navigation`), tribe CI/CD ajanı için `/mcp/cicd`, `/mcp/cicd-fintechbankx` vb.

## Mimari

```mermaid
flowchart LR
  subgraph Mac["Mac (yalnız 127.0.0.1)"]
    dev["Ajanlar / geliştirici / portal"] -->|"apikey"| kong
    subgraph apigw["Docker: apigw yığını"]
      kong["apigw-kong<br/>Kong OSS 3.9, DB'siz<br/>:8800 proxy, :8802 durum"]
      cat["apigw-catalog<br/>nginx, salt okunur katalog"]
    end
    kong -->|"/registry/*"| cat
    kong -->|"/mcp/* (host.docker.internal)"| mcp["23 ajan MCP sunucusu<br/>agent-squads-mcp-* :7100-7123"]
    reg[("Kayıt deposu (git)<br/>registry/ + nfr-classes/")] -->|"tools/generate.py"| cfg["kong.yml + catalog.json<br/>+ catalog-info.yaml"]
    cfg --> kong
    cfg --> cat
    sync["tools/sync.mjs<br/>LaunchAgent, 30 dk"] -->|"health, tools/list"| mcp
    sync -->|"/status, /metrics"| kong
    sync -->|"sıralı GET, değişince tek yorum"| kaneo["Kaneo :5173"]
    scan["tools/scan.py + build_registry.py"] -->|"salt okuma"| repos["GitHub repoları (sığ kopya)<br/>+ estate envanteri"]
    scan --> reg
    kaneo -->|"ürün ve domain kartları"| scan
  end
```

## Aktif NFR'lar (hepsi Kong OSS eklentisi)

| NFR | Nasıl | Sınıfa göre |
|---|---|---|
| Kimlik doğrulama | key-auth (`apikey` başlığı, sorgu ve gövdede anahtar kabul edilmez, anahtar arka uca gitmez) | hepsi |
| Yetki | acl: MCP rotası yalnız sahibi squad + portal + izleme; kayıt API'si tribe üyeleri + portal + izleme | hepsi |
| MCP koruması | post-function: portal ve izleme hesabı yalnız okuma (initialize, tools/list...) yapabilir; silme araçları her sınıfta, yazma araçları "kritik" sınıfta gateway'de engellenir | kritik / standart / deneysel |
| Oran sınırı | rate-limiting, yerel politika, tüketici başına | kritik 60/dk, standart 120/dk, deneysel 30/dk (MCP: 30/60/20) |
| İstek boyutu | request-size-limiting | 1 MB / 4 MB / 1 MB |
| İzlenebilirlik | correlation-id (`X-Correlation-ID`, yanıtta da döner) | hepsi |
| CORS | yalnız localhost:5173 ve localhost:3000 | hepsi |
| Ağ kısıtı | ip-restriction: yalnız yerel ve özel ağlar | hepsi |
| Metrik | prometheus (istek, gecikme, bant, upstream sağlığı, tüketici başına) | hepsi |
| Erişim kaydı | file-log, `gateway/logs/access.log`; anahtar, yetki, çerez ve oturum başlıkları maskelenir | hepsi |
| Önbellek | proxy-cache yalnız kayıt API'sinin GET yanıtları | kritik 30 sn, standart 60 sn, deneysel yok |
| Zaman aşımı / yeniden deneme | servis ayarları; MCP için uzun okuma süresi (akış için 60 dk) ve yanıt tamponlama kapalı | kritik 1, standart 2, deneysel 0 yeniden deneme |
| Sağlık kontrolü | upstream aktif (/health, 10 sn) + pasif (5 hata) | hepsi |
| TLS | Yerelde yok (yalnız 127.0.0.1). Dışa açılırsa Kong'a sertifika eklenir, OSS ile yapılır | - |

Kullanılmayanlar: request-termination ve bot-detection gerekmedi. Lisans gerektiren hiçbir şey (Kong Enterprise eklentileri, Konnect, Dev Portal, OpenID Connect eklentisi, decK'in Konnect özellikleri) kullanılmadı. Kong 3.10 ve sonrası resmi OSS imajı yayımlanmadığı için lisanssız kalmak adına `kong:3.9` (Apache-2.0) seçildi.

## Ürünler (özet)

Sayılar koddan ve repo dosyalarından taranmıştır. "unknown" = bulunamadı. Tam listeler `docs/products/<ürün>.md` dosyalarında.

