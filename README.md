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


| Tribe | Ürün | NFR | Repo | API | Entegrasyon | MCP |
|---|---|---|---|---|---|---|
| COPUR Portfolio & EA Observability | COPUR Portfolio | deneysel | 2 (2 mevcut) | 0 | 0 | 1 |
| Daily News Intelligence | Daily EV News | standart | 2 (2 mevcut) | 139 | 60 | 1 |
| Daily News Intelligence | Daily News Agent | standart | 2 (2 mevcut) | 47 | 8 | 1 |
| COPUR Portfolio & EA Observability | EA Observer | deneysel | 1 (1 mevcut) | 1 | 0 | 1 |
| FinTechBankX Banking | Enterprise Loan Management System (ELMS) | kritik | 3 (3 mevcut) | 266 | 84 | 1 |
| EV PnC Tribe | EV PnC Consent | kritik | 9 (6 mevcut) | 31 | 25 | 1 |
| EV PnC Tribe | EV PnC Platform | kritik | 21 (14 mevcut) | 45 | 19 | 7 |
| FinTechBankX Banking | FinTechBankX Platform | kritik | 32 (32 mevcut) | 178 | 56 | 1 |
| FinTechBankX Banking | MasruFi Framework | kritik | 1 (1 mevcut) | 1 | 7 | 1 |
| Agentive Enterprise Architecture | OPF Agentive Open Finance Platform | kritik | 3 (3 mevcut) | 39 | 32 | 1 |
| Agentive Enterprise Architecture | RedBank Agentive Framework (TypeScript) | standart | 2 (2 mevcut) | 20 | 17 | 1 |
| Agentive Enterprise Architecture | X_Bank Agentive Architecture Framework (Java) | standart | 3 (3 mevcut) | 4 | 21 | 1 |


Toplam: 12 ürün, 771 API, 329 entegrasyon noktası, 23 MCP sunucusu (5'i tribe CI/CD ajanı).


## Ürün başına üç liste


### COPUR Portfolio (COPUR Portfolio & EA Observability)

Sahip: prt squad · NFR: deneysel · Kaneo: DOM-1 · Ayrıntı: [docs/products/copur-portfolio.md](docs/products/copur-portfolio.md)


**API'ler:** bulunamadı (unknown)


**Entegrasyonlar:** bulunamadı (unknown)


**MCP:** `agent-squads-mcp-prt-agent-1` port 7122, gateway `/mcp/prt`, kaneo-mcp 0.1.14, 41 araç


### Daily EV News (Daily News Intelligence)

Sahip: den squad · NFR: standart · Kaneo: DOM-1, DOM-2 · Ayrıntı: [docs/products/daily-ev-news.md](docs/products/daily-ev-news.md)


**API'ler:** `daily-ev-news-agent`: rest 130; `daily-ev-news-serverless-go`: rest 8, openapi 1 (Daily EV News target API)


**Entegrasyonlar:** platform bağımlılığı (10): Anthropic, Elasticsearch/OpenSearch, Kafka, Keycloak/OIDC, MCP SDK, MongoDB, Ollama, OpenAI, Prometheus/OpenTelemetry, Redis; dış sistem (38): api.x.ai, api.x.com, apigateway.epdk.gov.tr, beefull.com, carboncredits.com, chargedevs.com, electrek.co, epdk.gov.tr, esarj.com, feeds.highgearmedia.com, google.serper.dev, huggingface.co …; olay kanalı (11): topic:dedup.run.requested, topic:ingestion.completed, topic:news.raw.ingested, topic:pipeline.operation.requested.v1, topic:pricing.aggregation.completed, topic:pricing.notification.created, topic:pricing.scrape.completed, topic:pricing.scrape.failed, topic:pricing.scrape.requested, topic:scheduler.job.run.requested, topic:scraper.improvement.implementation.requested.v1; başka ürün (1): product:daily-news-agent


**MCP:** `agent-squads-mcp-den-agent-1` port 7119, gateway `/mcp/den`, kaneo-mcp 0.1.14, 41 araç


### Daily News Agent (Daily News Intelligence)

Sahip: dna squad · NFR: standart · Kaneo: DOM-1, DOM-2, DOM-3 · Ayrıntı: [docs/products/daily-news-agent.md](docs/products/daily-news-agent.md)


**API'ler:** `daily-news-agent`: openapi 2, rest 43 (Internal JWT Lifecycle Service, Keycloak Gateway AAA); `dashboard-service`: rest 2


**Entegrasyonlar:** platform bağımlılığı (1): OpenAI; dış sistem (7): api.openai.com, api.twitter.com, api.x.ai, google.serper.dev, huggingface.co, router.huggingface.co, x.com


**MCP:** `agent-squads-mcp-dna-agent-1` port 7120, gateway `/mcp/dna`, kaneo-mcp 0.1.14, 41 araç


### EA Observer (COPUR Portfolio & EA Observability)

Sahip: eao squad · NFR: deneysel · Kaneo: DOM-1 · Ayrıntı: [docs/products/ea-observer.md](docs/products/ea-observer.md)


**API'ler:** `enterprise-architecture-observer`: rest 1


**Entegrasyonlar:** bulunamadı (unknown)


**MCP:** `agent-squads-mcp-eao-agent-1` port 7123, gateway `/mcp/eao`, kaneo-mcp 0.1.14, 41 araç


### Enterprise Loan Management System (ELMS) (FinTechBankX Banking)

Sahip: elms squad · NFR: kritik · Kaneo: DOM-10, DOM-3, DOM-1, DOM-9, DOM-6, DOM-8, DOM-5, DOM-4, DOM-7 · Ayrıntı: [docs/products/elms.md](docs/products/elms.md)


**API'ler:** `enhanced-loan-management`: openapi 2, rest 15 (Enterprise Banking Loan Management API, Loan Management System API); `enterprise-loan-management-system`: rest 234, openapi 15 (ATM Directory Service API, Banking Metadata Enrichment Service API, Business Financial Data Service API, Compliance Context Service API, Confirmation of Payee Verification Service )


**Entegrasyonlar:** platform bağımlılığı (16): Elasticsearch/OpenSearch, Kafka, Keycloak/OIDC, MongoDB, OpenAI, PostgreSQL, Prometheus/OpenTelemetry, RabbitMQ/AMQP, Redis, Spring AI/LangChain; dış sistem (51): acme-v02.api.letsencrypt.org, admin.loanmanagement.com, api.bank.com, api.credit-bureau.com, api.enterprise-banking.com, api.enterprisebank.com, api.frauddetection.com, api.loanmanagement.com, api.openai.com, api.sandbox.openfinance.ae, app.loanmanagement.com, auth.bank.com …; olay kanalı (15): topic:amanahfi.islamic.events, topic:banking.audit.events, topic:banking.customer.events, topic:banking.loan.events, topic:banking.payment.events, topic:compliance-events, topic:customer-events, topic:evt.ln.loan.disbursed.v1, topic:evt.ln.loan.fully-paid.v1, topic:evt.pay.payment.failed.v1, topic:loan-events, topic:masrufi.events …; başka ürün (2): product:fintechbankx-platform, product:masrufi


**MCP:** `agent-squads-mcp-elms-agent-1` port 7112, gateway `/mcp/elms`, kaneo-mcp 0.1.14, 41 araç


### EV PnC Consent (EV PnC Tribe)

Sahip: consent squad · NFR: kritik · Kaneo: PRD-22, PRD-23, PRD-24, PRD-25, PRD-26, PRD-27, PRD-28, PRD-29, PRD-30, DOM-10, DOM-17 · Ayrıntı: [docs/products/ev-pnc-consent.md](docs/products/ev-pnc-consent.md)


**API'ler:** `EV_PnC_Consent_contracts`: asyncapi 1, openapi 1 (EV Owners Roaming Consent API, EV Owners Roaming Consent Events); `EV_PnC_Consent_decision`: rest 3; `EV_PnC_Consent_registry`: rest 26


**Entegrasyonlar:** dış sistem (1): errors.evpnc.org; olay kanalı (23): topic:consumeDecisionLogged, topic:consumeGrantEventLogged, topic:consumeNoticePublished, topic:consumeRevocationPropagationChanges, topic:consumeRightsRequestChanges, topic:consumeRoamingGrantChanges, topic:consumeSafeguardChanges, topic:decisionLogged, topic:ev.consent.decision-logged.v1, topic:grantEventLogged, topic:noticePublished, topic:publishDecisionLogged …; başka ürün (1): product:ev-pnc-platform


**MCP:** `agent-squads-mcp-consent-agent-1` port 7102, gateway `/mcp/consent`, kaneo-mcp 0.1.14, 41 araç


### EV PnC Platform (EV PnC Tribe)

Sahip: navigation, roaming, telemetry, platform, invoicing, payments, security squad · NFR: kritik · Kaneo: PRD-1, PRD-2, PRD-3, PRD-4, PRD-5, PRD-6, PRD-7, PRD-8, PRD-9, PRD-10, PRD-11, PRD-12, PRD-13, PRD-14, PRD-15, PRD-16, PRD-17, PRD-18, PRD-19, PRD-20, PRD-21, DOM-11, DOM-16, DOM-13, DOM-14, DOM-12, DOM-8, DOM-9, DOM-5, DOM-4, DOM-3, DOM-6, DOM-7, DOM-1, DOM-17 · Ayrıntı: [docs/products/ev-pnc-platform.md](docs/products/ev-pnc-platform.md)


**API'ler:** `EV_PNC_hub-contracts`: openapi 8, asyncapi 2 (CCP Interface Description, CPS Interface Description, EST, GIREVE Trust Platform (PNCP) webhooks, eMSP view, Hubject OPCP webhook events (eMSP / MO receiver), OICP 2.3 CPO (pinned ); `EV_PNC_hub-gateway`: asyncapi 2 (GIREVE Trust Platform (PNCP) webhooks, eMSP view, Hubject OPCP webhook events (eMSP / MO receiver)); `EV_PNC_ocpi-emsp`: rest 25; `EV_PNC_pilot-analytics`: rest 3; `EV_PNC_simulator`: rest 5


**Entegrasyonlar:** dış sistem (12): api.anthropic.com, echs-q.e-clearing.net, echs.e-clearing.net, gireve-apis.stoplight.io, service-qa.hubject.com, service.hubject.com, www.e-clearing.net, www.gireve.com, www.meteringexample1234.com; platform bağımlılığı (4): OCPI/OCPP, PostgreSQL, Prometheus/OpenTelemetry; olay kanalı (2): topic:pcid-emaid-events; başka ürün (1): product:ev-pnc-consent


**MCP:** `agent-squads-mcp-navigation-agent-1` port 7101, gateway `/mcp/navigation`, kaneo-mcp 0.1.14, 41 araç; `agent-squads-mcp-roaming-agent-1` port 7103, gateway `/mcp/roaming`, kaneo-mcp 0.1.14, 41 araç; `agent-squads-mcp-telemetry-agent-1` port 7104, gateway `/mcp/telemetry`, kaneo-mcp 0.1.14, 41 araç; `agent-squads-mcp-platform-agent-1` port 7105, gateway `/mcp/platform`, kaneo-mcp 0.1.14, 41 araç; `agent-squads-mcp-invoicing-agent-1` port 7106, gateway `/mcp/invoicing`, kaneo-mcp 0.1.14, 41 araç; `agent-squads-mcp-payments-agent-1` port 7107, gateway `/mcp/payments`, kaneo-mcp 0.1.14, 41 araç; `agent-squads-mcp-security-agent-1` port 7108, gateway `/mcp/security`, kaneo-mcp 0.1.14, 41 araç


### FinTechBankX Platform (FinTechBankX Banking)

Sahip: fbx squad · NFR: kritik · Kaneo: DOM-10, DOM-3, DOM-11, DOM-1, DOM-2, DOM-9, DOM-6, DOM-8, DOM-5, DOM-4, DOM-7 · Ayrıntı: [docs/products/fintechbankx-platform.md](docs/products/fintechbankx-platform.md)


**API'ler:** `fintechbankx-customer-profile-kyc-core`: openapi 1, rest 7 (Customer Context Service API); `fintechbankx-governance-api-contracts-openapi-catalog`: openapi 13 (ATM Directory Service API, Banking Metadata Enrichment Service API, Business Financial Data Service API, Compliance Context Service API, Confirmation of Payee Verification Service ); `fintechbankx-lendingpayments-loan-lifecycle-core`: openapi 1, rest 15 (Loan Context Service API); `fintechbankx-lendingpayments-payment-orchestration-bulk-orchestration`: rest 25, openapi 1 (Bulk Orchestration Service API); `fintechbankx-lendingpayments-payment-orchestration-initiation-settlement`: rest 13, openapi 1 (Payment Context Service API); `fintechbankx-lendingpayments-payment-orchestration-recurring-mandates`: rest 27, openapi 1 (Recurring Mandates Service API); `fintechbankx-lendingpayments-payment-orchestration-request-to-pay`: rest 26, openapi 1 (Request to Pay Service API); `fintechbankx-openfinance-consent-auth-service`: openapi 2, rest 12 (Consent and Authorization Service API, Internal JWT Lifecycle Service); `fintechbankx-openfinance-corporate-data-business-financial`: openapi 1, rest 3 (Business Financial Data Service API); `fintechbankx-openfinance-open-data-atm-directory`: openapi 1, rest 1 (ATM Directory Service API); `fintechbankx-openfinance-open-data-products-catalog`: openapi 1, rest 1 (Open Products Catalog Service API); `fintechbankx-openfinance-payee-metadata-banking-metadata`: openapi 1, rest 4 (Banking Metadata Enrichment Service API); `fintechbankx-openfinance-payee-metadata-payee-verification`: openapi 1, rest 1 (Confirmation of Payee Verification Service API); `fintechbankx-openfinance-retail-data-personal-financial`: openapi 1, rest 4 (Personal Financial Data Service API); `fintechbankx-riskcompliance-compliance-evidence-core`: rest 2, openapi 1 (Compliance Context Service API); `fintechbankx-riskcompliance-risk-decisioning-core`: rest 2, openapi 1 (Risk Context Service API); `neo-fintechbankx-bpo-process-orchestration`: rest 6


**Entegrasyonlar:** platform bağımlılığı (37): Camunda/Zeebe, Kafka, Keycloak/OIDC, MongoDB, PostgreSQL, Prometheus/OpenTelemetry, Redis; dış sistem (16): acme-v02.api.letsencrypt.org, api.frauddetection.com, api.sandbox.openfinance.ae, backup.frauddetection.com, fapi.banking.enterprise.com, keycloak.banking.enterprise.com, keycloak.enterprisebank.com, truststore.pki.rds.amazonaws.com, www.omg.org; olay kanalı (1): topic:rtp.pay_requests.v1; başka ürün (2): product:elms, product:masrufi


**MCP:** `agent-squads-mcp-fbx-agent-1` port 7111, gateway `/mcp/fbx`, kaneo-mcp 0.1.14, 41 araç


### MasruFi Framework (FinTechBankX Banking)

Sahip: msf squad · NFR: kritik · Kaneo: DOM-10, DOM-3, DOM-1, DOM-4 · Ayrıntı: [docs/products/masrufi.md](docs/products/masrufi.md)


**API'ler:** `MasruFi_Framework`: openapi 1 (Loan Management System API)


**Entegrasyonlar:** platform bağımlılığı (2): PostgreSQL, Redis; dış sistem (4): runbooks.bank.com, search-banking-logs-apac.ap-southeast-2.es.amazonaws.com, search-banking-logs-eu.eu-central-1.es.amazonaws.com, search-banking-logs-us.us-east-1.es.amazonaws.com; başka ürün (1): product:elms


**MCP:** `agent-squads-mcp-msf-agent-1` port 7113, gateway `/mcp/msf`, kaneo-mcp 0.1.14, 41 araç


### OPF Agentive Open Finance Platform (Agentive Enterprise Architecture)

Sahip: opf squad · NFR: kritik · Kaneo: DOM-2, DOM-1, DOM-4, DOM-3 · Ayrıntı: [docs/products/opf-agentive-platform.md](docs/products/opf-agentive-platform.md)


**API'ler:** `OPF-Agentive-Platform`: rest 10; `OPF-Agentive-Platform-V3`: rest 11, openapi 1 (OPF Agentive Platform V3 API); `OPF_Agentive_Platform_V4`: rest 16, openapi 1 (OPF_Agentive_Platform_V4 API)


**Entegrasyonlar:** platform bağımlılığı (21): Kafka, Keycloak/OIDC, MCP SDK, MongoDB, PostgreSQL, Redis, Temporal; dış sistem (3): auth.opf.xbank.com; olay kanalı (7): topic:cbuae.openfinance.events, topic:fte.task.execute, topic:opf.pisp.payment-commands; başka ürün (1): product:xbank-agentive-framework


**MCP:** `agent-squads-mcp-opf-agent-1` port 7117, gateway `/mcp/opf`, kaneo-mcp 0.1.14, 41 araç


### RedBank Agentive Framework (TypeScript) (Agentive Enterprise Architecture)

Sahip: rbf squad · NFR: standart · Kaneo: DOM-2, DOM-1, DOM-5 · Ayrıntı: [docs/products/redbank-agentive-framework.md](docs/products/redbank-agentive-framework.md)


**API'ler:** `redbank-agentive-framework`: rest 20


**Entegrasyonlar:** platform bağımlılığı (2): Kafka, PostgreSQL; dış sistem (5): api.redbank.ae, api.slack.com, auth.redbank.ae, external-secrets.io, redbank.atlassian.net; olay kanalı (9): topic:redbank.accounts, topic:redbank.cards, topic:redbank.cmdb.cdc, topic:redbank.customer, topic:redbank.ledger, topic:redbank.lending, topic:redbank.openfinance, topic:redbank.payments, topic:workflow.completed; başka ürün (1): product:xbank-agentive-framework


**MCP:** `agent-squads-mcp-rbf-agent-1` port 7116, gateway `/mcp/rbf`, kaneo-mcp 0.1.14, 41 araç


### X_Bank Agentive Architecture Framework (Java) (Agentive Enterprise Architecture)

Sahip: xbf squad · NFR: standart · Kaneo: DOM-2, DOM-1, DOM-4, DOM-3, DOM-5 · Ayrıntı: [docs/products/xbank-agentive-framework.md](docs/products/xbank-agentive-framework.md)


**API'ler:** `AgentiveArchitectureFW_v3`: rest 4


**Entegrasyonlar:** platform bağımlılığı (18): Anthropic, Google Gemini/Vertex, Kafka, OpenAI, PostgreSQL, Redis, Spring AI/LangChain, Temporal; olay kanalı (3): topic:temporal-intent-events


**MCP:** `agent-squads-mcp-xbf-agent-1` port 7115, gateway `/mcp/xbf`, kaneo-mcp 0.1.14, 41 araç


### Tribe ortak MCP sunucuları

- Agentive Enterprise Architecture: `agent-squads-mcp-cicdive-agent-1` port 7114, gateway `/mcp/cicdive`, 41 araç

- COPUR Portfolio & EA Observability: `agent-squads-mcp-cicd-portfolio-agent-1` port 7121, gateway `/mcp/cicd-portfolio`, 41 araç

- Daily News Intelligence: `agent-squads-mcp-cicd-dailynews-agent-1` port 7118, gateway `/mcp/cicd-dailynews`, 41 araç

- EV PnC Tribe: `agent-squads-mcp-cicd-agent-1` port 7100, gateway `/mcp/cicd`, 41 araç · ürüne bağlanamayan Kaneo kartları: DOM-2, DOM-15

- FinTechBankX Banking: `agent-squads-mcp-cicd-fintechbankx-agent-1` port 7110, gateway `/mcp/cicd-fintechbankx`, 41 araç


## Ürünler arası bağımlılık grafiği


Kaynak: `~/kaneo-pm-work/estate/copur-dependency-edges.csv` (katalog/araç/gürültü atıfları hariç). Kalın ok = kod/CI/yapılandırma atfı, kesikli ok = yalnız doküman atfı. Sayı = repo çifti.

```mermaid
flowchart LR
  subgraph T_agentive_ea["Agentive Enterprise Architecture"]
    xbank_agentive_framework["X_Bank Agentive Architecture Framework (Java)"]
    redbank_agentive_framework["RedBank Agentive Framework (TypeScript)"]
    opf_agentive_platform["OPF Agentive Open Finance Platform"]
  end
  subgraph T_copur_portfolio["COPUR Portfolio & EA Observability"]
    copur_portfolio["COPUR Portfolio"]
    ea_observer["EA Observer"]
  end
  subgraph T_daily_news["Daily News Intelligence"]
    daily_ev_news["Daily EV News"]
    daily_news_agent["Daily News Agent"]
  end
  subgraph T_ev_pnc["EV PnC Tribe"]
    ev_pnc_platform["EV PnC Platform"]
    ev_pnc_consent["EV PnC Consent"]
  end
  subgraph T_fintechbankx["FinTechBankX Banking"]
    fintechbankx_platform["FinTechBankX Platform"]
    elms["Enterprise Loan Management System (ELMS)"]
    masrufi["MasruFi Framework"]
  end
  daily_ev_news ==>|1| daily_news_agent
  elms ==>|1| masrufi
  elms -.->|26| fintechbankx_platform
  ev_pnc_consent ==>|78| ev_pnc_platform
  ev_pnc_platform ==>|16| ev_pnc_consent
  fintechbankx_platform ==>|26| elms
  fintechbankx_platform ==>|4| masrufi
  masrufi -.->|1| elms
  opf_agentive_platform ==>|1| xbank_agentive_framework
  redbank_agentive_framework ==>|1| xbank_agentive_framework
```

## Ortak platform bağımlılıkları (ürün → teknoloji)
```mermaid
flowchart LR
  daily_ev_news --> mongodb(["MongoDB"])
  daily_ev_news --> kafka(["Kafka"])
  daily_ev_news --> ollama(["Ollama"])
  daily_ev_news --> redis(["Redis"])
  daily_ev_news --> keycloak_oidc(["Keycloak/OIDC"])
  daily_ev_news --> elasticsearch_opensearch(["Elasticsearch/OpenSearch"])
  daily_ev_news --> openai(["OpenAI"])
  daily_ev_news --> anthropic(["Anthropic"])
  daily_ev_news --> prometheus_opentelemetry(["Prometheus/OpenTelemetry"])
  daily_ev_news --> mcp_sdk(["MCP SDK"])
  daily_news_agent --> openai(["OpenAI"])
  elms --> postgresql(["PostgreSQL"])
  elms --> redis(["Redis"])
  elms --> kafka(["Kafka"])
  elms --> keycloak_oidc(["Keycloak/OIDC"])
  elms --> openai(["OpenAI"])
  elms --> spring_ai_langchain(["Spring AI/LangChain"])
  elms --> prometheus_opentelemetry(["Prometheus/OpenTelemetry"])
  elms --> elasticsearch_opensearch(["Elasticsearch/OpenSearch"])
  elms --> mongodb(["MongoDB"])
  elms --> rabbitmq_amqp(["RabbitMQ/AMQP"])
  ev_pnc_platform --> postgresql(["PostgreSQL"])
  ev_pnc_platform --> ocpi_ocpp(["OCPI/OCPP"])
  ev_pnc_platform --> prometheus_opentelemetry(["Prometheus/OpenTelemetry"])
  fintechbankx_platform --> camunda_zeebe(["Camunda/Zeebe"])
  fintechbankx_platform --> postgresql(["PostgreSQL"])
  fintechbankx_platform --> kafka(["Kafka"])
  fintechbankx_platform --> redis(["Redis"])
  fintechbankx_platform --> keycloak_oidc(["Keycloak/OIDC"])
  fintechbankx_platform --> prometheus_opentelemetry(["Prometheus/OpenTelemetry"])
  fintechbankx_platform --> mongodb(["MongoDB"])
  masrufi --> postgresql(["PostgreSQL"])
  masrufi --> redis(["Redis"])
  opf_agentive_platform --> mongodb(["MongoDB"])
  opf_agentive_platform --> kafka(["Kafka"])
  opf_agentive_platform --> temporal(["Temporal"])
  opf_agentive_platform --> keycloak_oidc(["Keycloak/OIDC"])
  opf_agentive_platform --> postgresql(["PostgreSQL"])
  opf_agentive_platform --> redis(["Redis"])
  opf_agentive_platform --> mcp_sdk(["MCP SDK"])
  redbank_agentive_framework --> kafka(["Kafka"])
  redbank_agentive_framework --> postgresql(["PostgreSQL"])
  xbank_agentive_framework --> postgresql(["PostgreSQL"])
  xbank_agentive_framework --> redis(["Redis"])
  xbank_agentive_framework --> kafka(["Kafka"])
  xbank_agentive_framework --> temporal(["Temporal"])
  xbank_agentive_framework --> spring_ai_langchain(["Spring AI/LangChain"])
  xbank_agentive_framework --> openai(["OpenAI"])
  xbank_agentive_framework --> anthropic(["Anthropic"])
  xbank_agentive_framework --> google_gemini_vertex(["Google Gemini/Vertex"])
```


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
