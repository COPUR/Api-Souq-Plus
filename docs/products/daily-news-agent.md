# Daily News Agent

Tribe: **Daily News Intelligence** · Sahip squad: dna · NFR sınıfı: **standart** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-1 News Aggregation, DOM-2 Persistence (MongoDB 8), DOM-3 Dashboard UI

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/daily-news-agent` · MCP: `http://127.0.0.1:8800/mcp/dna`

Sayılar: 47 API (openapi 2, rest 45), 8 entegrasyon, 1 MCP sunucusu, 2 repo (2 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| daily-news-agent | dna | News Aggregation (core API) | var | 5b81b77 | - | DOM-2, DOM-3, DOM-1 |
| dashboard-service | dna | Dashboard UI | var | e6e0487 | - | DOM-3, DOM-1 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| daily-news-agent | openapi |  | Keycloak Gateway AAA | docs/openapi/keycloak-gateway-aaa.yaml | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | openapi |  | Internal JWT Lifecycle Service | docs/openapi/internal-jwt-lifecycle.yaml | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /health | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /auth/config | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /aaa/me | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /aaa/policies | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /authenticate | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /logout | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /business | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /health/verbose | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /system/config | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | PUT | /system/config/:key | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /system/secrets | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | PUT | /system/secrets/:key | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | DELETE | /system/secrets/:key | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /sources | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /sources/health | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /sources | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | PUT | /sources/:sourceId | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /sources/:sourceId/toggle | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | DELETE | /sources/:sourceId | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /articles/page | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | PATCH | /articles/:articleId/status | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /clusters/:clusterId | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /pipeline/run | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /pipeline/run/async | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /pipeline/runs/page | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /pipeline/runs/:runId/logs/page | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /system/logs/recent | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /system/metrics | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /system/recovery | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /posts/latest | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /posts/:postDate | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /newsletter/documents/latest | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /newsletter/documents/page | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /newsletter/documents/:documentId | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /newsletter/documents/:documentId/versions | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/save-draft | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/refine | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/authorize | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/post-to-x | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/manual-posted | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/delete | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | POST | /newsletter/documents/:documentId/rollback | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| daily-news-agent | rest | GET | /stats | src/routes/api.ts | not-routed (servis yerelde çalışmıyor) |
| dashboard-service | rest | GET | /health | src/server.ts | not-routed (servis yerelde çalışmıyor) |
| dashboard-service | rest | GET | / | src/server.ts | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| daily-news-agent | platform-dependency | OpenAI | ai-llm | outbound | https | unknown |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | package.json |
| daily-news-agent | external-system | api.x.ai | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/config/env.ts |
| daily-news-agent | external-system | google.serper.dev | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/config/env.ts |
| daily-news-agent | external-system | api.openai.com | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/routes/api.ts |
| daily-news-agent | external-system | huggingface.co | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/routes/api.ts |
| daily-news-agent | external-system | api.twitter.com | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/routes/api.ts |
| daily-news-agent | external-system | x.com | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/services/xPublisher.ts |
| daily-news-agent | external-system | router.huggingface.co | external-http | outbound | https | external |  | News Aggregation (core API) | DOM-2, DOM-3, DOM-1 | src/services/huggingface.ts |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-dna-agent-1 | streamable-http | 7120 | /mcp/dna | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
