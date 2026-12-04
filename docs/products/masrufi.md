# MasruFi Framework

Tribe: **FinTechBankX Banking** · Sahip squad: msf · NFR sınıfı: **kritik** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-10 Islamic Finance, DOM-3 Open Finance, DOM-1 Lending, DOM-4 Payments

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/masrufi` · MCP: `http://127.0.0.1:8800/mcp/msf`

Sayılar: 1 API (openapi 1), 7 entegrasyon, 1 MCP sunucusu, 1 repo (1 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| MasruFi_Framework | msf | Islamic Finance | var | 3761419 | - | DOM-4, DOM-3, DOM-10, DOM-1 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| MasruFi_Framework | openapi |  | Loan Management System API | docs/api/openapi.yml | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| MasruFi_Framework | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Islamic Finance | DOM-4, DOM-3, DOM-10, DOM-1 | build.gradle, docker-compose.yml |
| MasruFi_Framework | platform-dependency | Redis | cache | outbound | redis | unknown |  | Islamic Finance | DOM-4, DOM-3, DOM-10, DOM-1 | build.gradle, docker-compose.yml |
| MasruFi_Framework | external-system | runbooks.bank.com | external-http | outbound | https | external |  | Islamic Finance | DOM-4, DOM-3, DOM-10, DOM-1 | docs/technology-architecture/observability/alerting/prometheus-alerts.yml |
| MasruFi_Framework | external-system | search-banking-logs-eu.eu-central-1.es.amazonaws.com | external-http | outbound | https | external |  | Islamic Finance | DOM-4, DOM-3, DOM-10, DOM-1 | docs/technology-architecture/observability/config/data-residency/eu-config.yml |
| MasruFi_Framework | external-system | search-banking-logs-us.us-east-1.es.amazonaws.com | external-http | outbound | https | external |  | Islamic Finance | DOM-4, DOM-3, DOM-10, DOM-1 | docs/technology-architecture/observability/config/data-residency/us-config.yml |
| MasruFi_Framework | external-system | search-banking-logs-apac.ap-southeast-2.es.amazonaws.com | external-http | outbound | https | external |  | Islamic Finance | DOM-4, DOM-3, DOM-10, DOM-1 | docs/technology-architecture/observability/config/data-residency/apac-config.yml |
| (çoklu) | product-dependency | product:elms | internal-product | outbound | name-ref | elms | yalnız doküman atfı | unknown | - | docs/DEPLOYMENT_GUIDE_COMPREHENSIVE.md, docs/DEVELOPER_GUIDE.md |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-msf-agent-1 | streamable-http | 7113 | /mcp/msf | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
