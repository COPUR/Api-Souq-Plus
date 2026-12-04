# X_Bank Agentive Architecture Framework (Java)

Tribe: **Agentive Enterprise Architecture** · Sahip squad: xbf · NFR sınıfı: **standart** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-2 Architecture & Governance, DOM-1 Agent Orchestration, DOM-4 AI Data Controls, DOM-3 Open Finance, DOM-5 DORA

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/xbank-agentive-framework` · MCP: `http://127.0.0.1:8800/mcp/xbf`

Sayılar: 4 API (rest 4), 21 entegrasyon, 1 MCP sunucusu, 3 repo (3 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| AgentiveArchitectureFW_v3 | xbf | Agent Orchestration (Temporal); Architecture Governance | var | b87c17a | - | DOM-1, DOM-2 |
| EA-Agentive-Platform-v3 | xbf | Agent Orchestration (Temporal); Architecture Governance | var | 7fc1cde | - | DOM-1, DOM-2 |
| X_Bank-Agentive-Architecture-Framework | xbf | Agent Orchestration (Temporal); Architecture Governance | var | c8f641a | - | DOM-3, DOM-4, DOM-5, DOM-1, DOM-2 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| AgentiveArchitectureFW_v3 | rest | GET | /api/v1/accounts/{accountId}/balance | src/main/java/com/xbank/harness/openfinance/adapter/in/web/AccountBalanceController.java | not-routed (servis yerelde çalışmıyor) |
| AgentiveArchitectureFW_v3 | rest | GET | /health/live | src/main/java/com/xbank/harness/openfinance/adapter/in/web/HealthController.java | not-routed (servis yerelde çalışmıyor) |
| AgentiveArchitectureFW_v3 | rest | GET | /health/ready | src/main/java/com/xbank/harness/openfinance/adapter/in/web/HealthController.java | not-routed (servis yerelde çalışmıyor) |
| AgentiveArchitectureFW_v3 | rest | POST | /api/v1/cards/authorize | src/main/java/com/xbank/harness/openfinance/adapter/in/web/CardAuthorizationController.java | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| AgentiveArchitectureFW_v3 | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | compose.yaml, pom.xml |
| AgentiveArchitectureFW_v3 | platform-dependency | Redis | cache | outbound | redis | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | compose.yaml, pom.xml |
| AgentiveArchitectureFW_v3 | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | compose.yaml, pom.xml |
| AgentiveArchitectureFW_v3 | platform-dependency | Temporal | workflow | outbound | grpc | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml |
| AgentiveArchitectureFW_v3 | platform-dependency | Spring AI/LangChain | ai-llm | outbound | https | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml |
| EA-Agentive-Platform-v3 | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml, src/main/resources/application.yml |
| EA-Agentive-Platform-v3 | platform-dependency | Redis | cache | outbound | redis | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml, src/main/resources/application.yml |
| EA-Agentive-Platform-v3 | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml, src/main/resources/application.yml |
| EA-Agentive-Platform-v3 | platform-dependency | Temporal | workflow | outbound | grpc | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml |
| EA-Agentive-Platform-v3 | platform-dependency | Spring AI/LangChain | ai-llm | outbound | https | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | pom.xml |
| EA-Agentive-Platform-v3 | platform-dependency | OpenAI | ai-llm | outbound | https | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | src/main/resources/application.yml |
| EA-Agentive-Platform-v3 | platform-dependency | Anthropic | ai-llm | outbound | https | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | src/main/resources/application.yml |
| EA-Agentive-Platform-v3 | platform-dependency | Google Gemini/Vertex | ai-llm | outbound | https | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-1, DOM-2 | src/main/resources/application.yml |
| X_Bank-Agentive-Architecture-Framework | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-3, DOM-4, DOM-5, DOM-1, DOM-2 | pom.xml, src/main/resources/application.yml |
| X_Bank-Agentive-Architecture-Framework | platform-dependency | Redis | cache | outbound | redis | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-3, DOM-4, DOM-5, DOM-1, DOM-2 | pom.xml, src/main/resources/application.yml |
| X_Bank-Agentive-Architecture-Framework | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-3, DOM-4, DOM-5, DOM-1, DOM-2 | pom.xml, src/main/resources/application.yml |
| X_Bank-Agentive-Architecture-Framework | platform-dependency | Temporal | workflow | outbound | grpc | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-3, DOM-4, DOM-5, DOM-1, DOM-2 | pom.xml |
| X_Bank-Agentive-Architecture-Framework | platform-dependency | Spring AI/LangChain | ai-llm | outbound | https | unknown |  | Agent Orchestration (Temporal); Architecture Governance | DOM-3, DOM-4, DOM-5, DOM-1, DOM-2 | pom.xml |
| AgentiveArchitectureFW_v3 | event-channel | topic:temporal-intent-events | messaging | inbound | kafka/async | unknown |  | Agent Orchestration (Temporal); Architecture Governance | - | src/main/java/com/xbank/harness/orchestration/adapter/in/kafka/IntentListener.java |
| EA-Agentive-Platform-v3 | event-channel | topic:temporal-intent-events | messaging | inbound | kafka/async | unknown |  | Agent Orchestration (Temporal); Architecture Governance | - | src/main/java/com/agentive/platform/orchestration/adapter/in/kafka/IntentListener.java |
| X_Bank-Agentive-Architecture-Framework | event-channel | topic:temporal-intent-events | messaging | inbound | kafka/async | unknown |  | Agent Orchestration (Temporal); Architecture Governance | - | src/main/java/com/xbank/harness/orchestration/adapter/in/kafka/IntentListener.java |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-xbf-agent-1 | streamable-http | 7115 | /mcp/xbf | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
