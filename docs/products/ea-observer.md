# EA Observer

Tribe: **COPUR Portfolio & EA Observability** · Sahip squad: eao · NFR sınıfı: **deneysel** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-1 Portfolio & EA Observability

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/ea-observer` · MCP: `http://127.0.0.1:8800/mcp/eao`

Sayılar: 1 API (rest 1), 0 entegrasyon, 1 MCP sunucusu, 1 repo (1 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| enterprise-architecture-observer | eao | Portfolio Observability (TOGAF ADM / guardrails) | var | f5787e4 | - | DOM-1 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| enterprise-architecture-observer | rest | ANY | / | internal/web/web.go | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

Bulunamadı (unknown).


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-eao-agent-1 | streamable-http | 7123 | /mcp/eao | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
