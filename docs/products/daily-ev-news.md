# Daily EV News

Tribe: **Daily News Intelligence** · Sahip squad: den · NFR sınıfı: **standart** · Yaşam döngüsü: production-like · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-1 News Aggregation, DOM-2 Persistence (MongoDB 8)

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/daily-ev-news` · MCP: `http://127.0.0.1:8800/mcp/den`

Sayılar: 139 API (rest 138, openapi 1), 60 entegrasyon, 1 MCP sunucusu, 2 repo (2 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| daily-ev-news-agent | den | News Aggregation (EV); Persistence (MongoDB 8) | var | b207ce4 | - | DOM-2, DOM-1 |
| daily-ev-news-serverless-go | den | News Aggregation (target serverless architecture) | var | 35644e9 | - | DOM-2, DOM-1 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| daily-ev-news-agent | rest | GET | /articles/page | nodejs/scripts/verifyKeycloakDpopIntegration.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | / | nodejs/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /api | nodejs/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /.well-known/oauth-protected-resource | nodejs/src/editorialMcp/editorialHitlHttpRuntime.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /.well-known/oauth-protected-resource/mcp | nodejs/src/editorialMcp/editorialHitlHttpRuntime.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /health | nodejs/src/editorialMcp/editorialHitlHttpRuntime.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /metrics | nodejs/src/infrastructure/observability/metrics.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /oauth/x/callback | nodejs/src/routes/xOAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /oauth/x/connect | nodejs/src/routes/xOAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /oauth/x/status | nodejs/src/routes/xOAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /oauth/x/refresh | nodejs/src/routes/xOAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | DELETE | /oauth/x/connection | nodejs/src/routes/xOAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /stations | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /stations/id/:stationId | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /stations/search | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /stationsmobile/search | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /stations/getMinMaxPrice | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /brands | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /cities/list | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /districts/list/id/:cityId | nodejs/src/routes/epdkStations.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /schema | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /scaling | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /cpos | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /source-configs | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PUT | /source-configs/:cpoKey | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /source-configs/:cpoKey/toggle | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/sources/plan | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /cpos/:cpoKey/latest | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /cpos/:cpoKey/history | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /cpos/:cpoKey/comparison/latest | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /notifications | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /notifications/:notificationId/ack | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /cpos/:cpoKey/review | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /review/batch | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/tenants/run | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/sources/run | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /results/latest | nodejs/src/routes/cpoPricingEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /runs/latest | nodejs/src/routes/dedupEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /runs | nodejs/src/routes/dedupEngine.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /newsletter/documents/latest | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /newsletter/documents/page | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /newsletter/documents/:documentId | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /newsletter/news/:articleId/x-publishing-context | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /newsletter/documents/:documentId/versions | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/save-draft | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/refine | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/approve-convert-tr | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/authorize | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/post-to-x | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/news/:articleId/approval | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/news/:articleId/post-to-x | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/news/:articleId/approve-and-post-to-x | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/news/:articleId/prepare-x-post | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /posted-news/page | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/manual-posted | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/delete | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /newsletter/documents/:documentId/rollback | nodejs/src/routes/newsletter.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/preflight | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/operations/preview | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/operations/prepare | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/operations/accept | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/run | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/run/async | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/operations/:commandId/status | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/runs/page | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/runs/:runId | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/runs/:runId/trace | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/runs/:runId/output | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /pipeline/runs/:runId/recover | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /pipeline/runs/:runId/logs/page | nodejs/src/routes/pipeline.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /x/api-request | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /sources | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /sources/page | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /sources/health | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /taxonomy/packs | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /sources/test-scrape | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /sources | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PUT | /sources/:sourceId | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /x/preview | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /sources/:sourceId/toggle | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | DELETE | /sources/:sourceId | nodejs/src/routes/sources.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /local-llm/prompt | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /local-llm/runs/page | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /local-llm/runs/:runId | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /local-llm/sessions | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /local-llm/sessions/page | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /local-llm/sessions/:sessionId | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /local-llm/sessions/:sessionId/messages | nodejs/src/routes/localLlm.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /articles/:articleId | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /articles/:articleId/enrich | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /articles/enrich/backfill | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PATCH | /articles/:articleId/status | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /article-variants/page | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /article-variants/:variantId | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /clusters/:clusterId | nodejs/src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /scraper-improvements/proposals/page | nodejs/src/routes/scraperImprovements.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /scraper-improvements/proposals/from-run | nodejs/src/routes/scraperImprovements.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PATCH | /scraper-improvements/proposals/:proposalId/decision | nodejs/src/routes/scraperImprovements.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /authenticate | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /logout | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /business | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/setup-readiness | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /auth/policy | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /scheduler/jobs | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PUT | /scheduler/jobs/:jobId | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /scheduler/jobs/:jobId/run | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/config | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PUT | /system/config/:key | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/secrets | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | PUT | /system/secrets/:key | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | DELETE | /system/secrets/:key | nodejs/src/routes/platformAdmin.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /posts/latest | nodejs/src/routes/posts.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /posts/:postDate | nodejs/src/routes/posts.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /stats | nodejs/src/routes/posts.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /ready | nodejs/src/routes/health.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /health/verbose | nodejs/src/routes/health.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /auth/passkeys/status | nodejs/src/routes/passkeyAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /auth/passkeys/registration/options | nodejs/src/routes/passkeyAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /auth/passkeys/registration/verify | nodejs/src/routes/passkeyAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /auth/passkeys/authentication/options | nodejs/src/routes/passkeyAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /auth/passkeys/authentication/verify | nodejs/src/routes/passkeyAuth.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/logs/page | nodejs/src/routes/system.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/logs/recent | nodejs/src/routes/system.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/metrics | nodejs/src/routes/system.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /system/recovery | nodejs/src/routes/system.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /catalog/health | nodejs/src/routes/catalog.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /catalog/imports | nodejs/src/routes/catalog.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | GET | /catalog/products/:productId | nodejs/src/routes/catalog.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /catalog/migrations/reclassify | nodejs/src/routes/catalog.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-agent | rest | POST | /catalog/migrations/:runId/rollback | nodejs/src/routes/catalog.ts | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /v1/session/ | internal/tenantmanagement/adapters/inbound/handler_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /v1/internal/ | internal/tenantmanagement/adapters/inbound/handler_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /fail | internal/content/adapters/outbound/localspeech_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /html | internal/content/adapters/outbound/localspeech_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /empty | internal/content/adapters/outbound/localspeech_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /big | internal/content/adapters/outbound/localspeech_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /redirect | internal/content/adapters/outbound/localspeech_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | rest | ANY | /elsewhere | internal/content/adapters/outbound/localspeech_test.go | not-routed (servis yerelde çalışmıyor) |
| daily-ev-news-serverless-go | openapi |  | Daily EV News target API | docs/api/contracts/openapi-v1.yaml | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| daily-ev-news-agent | platform-dependency | MongoDB | database | outbound | mongodb | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | docker-compose.yml, nodejs/docker-compose.yml |
| daily-ev-news-agent | platform-dependency | Kafka | messaging | both | kafka | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | docker-compose.yml, nodejs/docker-compose.yml |
| daily-ev-news-agent | platform-dependency | Ollama | ai-llm | outbound | http | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | docker-compose.yml, nodejs/docker-compose.yml |
| daily-ev-news-agent | platform-dependency | Redis | cache | outbound | redis | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | platform-dependency | Keycloak/OIDC | identity | outbound | oidc | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | platform-dependency | Elasticsearch/OpenSearch | search | outbound | http | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | platform-dependency | OpenAI | ai-llm | outbound | https | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | platform-dependency | Anthropic | ai-llm | outbound | https | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | platform-dependency | Prometheus/OpenTelemetry | observability | outbound | http | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | platform-dependency | MCP SDK | mcp | both | mcp | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/package.json |
| daily-ev-news-agent | external-system | api.x.ai | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/config/env.ts |
| daily-ev-news-agent | external-system | google.serper.dev | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/config/env.ts |
| daily-ev-news-agent | external-system | sarjtr.epdk.gov.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/config/env.ts |
| daily-ev-news-agent | external-system | apigateway.epdk.gov.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/scripts/refreshCpoLicenseCatalog.ts |
| daily-ev-news-agent | external-system | router.huggingface.co | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/routes/localLlm.ts |
| daily-ev-news-agent | external-system | x.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/xPublisher.ts |
| daily-ev-news-agent | external-system | huggingface.co | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/huggingface.ts |
| daily-ev-news-agent | external-system | api.x.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/xApiV2.ts |
| daily-ev-news-agent | external-system | solarsarj.org | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/solarsarj.ts |
| daily-ev-news-agent | external-system | zes.net | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/zes.ts |
| daily-ev-news-agent | external-system | tumsarjlar.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/generic.ts |
| daily-ev-news-agent | external-system | epdk.gov.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/generic.ts |
| daily-ev-news-agent | external-system | www.trugo.com.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | esarj.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.shell.com.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.petrolofisi.com.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.aksasarj.com.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.oto-jet.com.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.voltrun.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | tuncmatikcharge.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | mycharge.com.tr | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.sharz.net | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | beefull.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | tam-sarj.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.ev-bee.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | www.tesla.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/cpoPricing/known.ts |
| daily-ev-news-agent | external-system | electrek.co | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | insideevs.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | theicct.org | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | chargedevs.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | www.electrive.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | www.greencarreports.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | feeds.highgearmedia.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | www.automobilwoche.de | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | www.autohome.com.cn | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | carboncredits.com | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | www.tu.berlin | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | external-system | www.iru.org | external-http | outbound | https | external |  | News Aggregation (EV); Persistence (MongoDB 8) | DOM-2, DOM-1 | nodejs/src/services/newsSources/catalog.ts |
| daily-ev-news-agent | event-channel | topic:pipeline.operation.requested.v1 | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/infrastructure/mongodb/pipelineOperationsRepository.ts |
| daily-ev-news-agent | event-channel | topic:scheduler.job.run.requested | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/scheduler.ts |
| daily-ev-news-agent | event-channel | topic:news.raw.ingested | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/pipeline.ts |
| daily-ev-news-agent | event-channel | topic:ingestion.completed | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/pipeline.ts |
| daily-ev-news-agent | event-channel | topic:pricing.scrape.requested | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/cpoPricingEngine/tenantOrchestrator.ts |
| daily-ev-news-agent | event-channel | topic:pricing.scrape.completed | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/cpoPricingEngine/tenantOrchestrator.ts |
| daily-ev-news-agent | event-channel | topic:pricing.scrape.failed | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/cpoPricingEngine/tenantOrchestrator.ts |
| daily-ev-news-agent | event-channel | topic:pricing.aggregation.completed | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/cpoPricingEngine/tenantOrchestrator.ts |
| daily-ev-news-agent | event-channel | topic:pricing.notification.created | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/cpoPricingEngine/tenantOrchestrator.ts |
| daily-ev-news-agent | event-channel | topic:dedup.run.requested | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/content/application.ts |
| daily-ev-news-agent | event-channel | topic:scraper.improvement.implementation.requested.v1 | messaging | unknown | kafka/async | unknown |  | News Aggregation (EV); Persistence (MongoDB 8) | - | nodejs/src/services/scraperImprovement/events.ts |
| (çoklu) | product-dependency | product:daily-news-agent | internal-product | outbound | evidence-link | daily-news-agent | kod/CI/yapılandırma atfı | unknown | - | daily-ev-news-agent README: Prisma/SQLite decommissioned -> predecessor, daily-news-agent DB file ev_news_node.db (Prisma/SQLite) |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-den-agent-1 | streamable-http | 7119 | /mcp/den | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
