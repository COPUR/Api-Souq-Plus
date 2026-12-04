# RedBank Agentive Framework (TypeScript)

Tribe: **Agentive Enterprise Architecture** · Sahip squad: rbf · NFR sınıfı: **standart** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-2 Architecture & Governance, DOM-1 Agent Orchestration, DOM-5 DORA

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/redbank-agentive-framework` · MCP: `http://127.0.0.1:8800/mcp/rbf`

Sayılar: 20 API (rest 20), 17 entegrasyon, 1 MCP sunucusu, 2 repo (2 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| redbank-agentive-enterprise-architecture | rbf | Agent Orchestration; Architecture Governance; DORA | var | 84fd8b6 | - | DOM-5, DOM-1, DOM-2 |
| redbank-agentive-framework | rbf | Agent Orchestration; Architecture Governance; DORA | var | 884d126 | - | DOM-5, DOM-1, DOM-2 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| redbank-agentive-framework | rest | GET | /healthz | packages/shared-core/src/http/activity_server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/activities/:name | packages/shared-core/src/http/activity_server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/webhooks/jira | apps/agent1-ingestion/src/webhook.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /v1/workflows | apps/console-ui/src/main.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /v1/workflows/:id | apps/console-ui/src/main.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/approvals/:id | apps/console-ui/src/main.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /api/session | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /api/approvals | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /api/decisions | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /api/approvals/:id/decision | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /api/workflows | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /api/workflows/:id | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /api/workflows/:id/recover | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /api/observation | apps/console-ui/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | GET | /openapi.json | apps/agent-gateway/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/intents | apps/agent-gateway/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/approvals/:requestId | apps/agent-gateway/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/workflows | apps/temporal-orchestrator/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/workflows/:id/signals | apps/temporal-orchestrator/src/server.ts | not-routed (servis yerelde çalışmıyor) |
| redbank-agentive-framework | rest | POST | /v1/workflows/:id/recover | apps/temporal-orchestrator/src/server.ts | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| redbank-agentive-enterprise-architecture | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | packages/shared-core/package.json |
| redbank-agentive-framework | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | docker-compose.yml, packages/shared-core/package.json |
| redbank-agentive-framework | external-system | external-secrets.io | external-http | outbound | https | external |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | deploy/k8s/overlays/live/external-secrets.yaml |
| redbank-agentive-framework | external-system | api.slack.com | external-http | outbound | https | external |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | packages/shared-core/src/adapters/approval/slack.ts |
| redbank-agentive-framework | external-system | redbank.atlassian.net | external-http | outbound | https | external |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | apps/agent5-dora/src/jira_rest_issue_tracker.test.ts |
| redbank-agentive-framework | external-system | api.redbank.ae | external-http | outbound | https | external |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | apps/domain-agent/src/generator.ts |
| redbank-agentive-framework | external-system | auth.redbank.ae | external-http | outbound | https | external |  | Agent Orchestration; Architecture Governance; DORA | DOM-5, DOM-1, DOM-2 | apps/domain-agent/src/generator.ts |
| redbank-agentive-framework | event-channel | topic:redbank.cmdb.cdc | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/adapters/events/kafka_rest_bus.test.ts |
| redbank-agentive-framework | event-channel | topic:redbank.accounts | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:redbank.cards | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:redbank.payments | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:redbank.lending | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:redbank.customer | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:redbank.ledger | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:redbank.openfinance | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | packages/shared-core/src/schema/domains.ts |
| redbank-agentive-framework | event-channel | topic:workflow.completed | messaging | unknown | kafka/async | unknown |  | Agent Orchestration; Architecture Governance; DORA | - | apps/console-ui/src/metrics.test.ts |
| (çoklu) | product-dependency | product:xbank-agentive-framework | internal-product | outbound | evidence-link | xbank-agentive-framework | kod/CI/yapılandırma atfı | unknown | - | same 5-agent model agent1-ingestion..agent5-dora (code identifiers) |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-rbf-agent-1 | streamable-http | 7116 | /mcp/rbf | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
