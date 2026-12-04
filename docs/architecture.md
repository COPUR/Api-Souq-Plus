# Mimari

README'deki mimari diyagram ve NFR tablosu bu dosyanın özetidir. Bileşenler:

- `apigw-kong` (kong:3.9, Kong Gateway OSS, DB'siz). Proxy `127.0.0.1:8800`, durum ve metrik `127.0.0.1:8802`. Yönetim API'si kapalı. Bellek 1 GB, 1 işlemci, ayrıcalıksız, docker.sock bağlı değil.
- `apigw-catalog` (nginx, ayrıcalıksız imaj, salt okunur dosya sistemi). Yalnız Docker içi ağda (`apigw-net`), dışarıya port açmaz. `catalog/` klasörünü sunar. Bellek 512 MB, 0,5 işlemci.
- Ajan MCP sunucularına `host.docker.internal:<port>` üzerinden gidilir; Kaneo, postgres ve `agent-squads-*` konteynerlerine dokunulmaz, ağlarına bağlanılmaz.

## İstek akışı (MCP)

```mermaid
sequenceDiagram
  participant C as İstemci (squad / portal)
  participant K as Kong (apigw-kong)
  participant M as Ajan MCP sunucusu
  C->>K: POST /mcp/fbx (apikey, JSON-RPC)
  K->>K: ip-restriction, correlation-id, key-auth, acl, rate-limiting, boyut sınırı
  K->>K: MCP koruması (salt-okur hesap / silme / kritik sınıfta yazma)
  K->>M: POST /mcp (Host 127.0.0.1, anahtar iletilmez)
  M-->>K: JSON-RPC yanıtı
  K-->>C: yanıt + X-Correlation-ID + RateLimit başlıkları + X-NFR-Class
```
