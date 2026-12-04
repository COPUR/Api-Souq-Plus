# OPF Agentive Open Finance Platform

Tribe: **Agentive Enterprise Architecture** · Sahip squad: opf · NFR sınıfı: **kritik** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: yok (bu tribe’da ürün panosu yok)  
Kaneo domain kartları: DOM-2 Architecture & Governance, DOM-1 Agent Orchestration, DOM-4 AI Data Controls, DOM-3 Open Finance

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/opf-agentive-platform` · MCP: `http://127.0.0.1:8800/mcp/opf`

Sayılar: 39 API (rest 37, openapi 2), 32 entegrasyon, 1 MCP sunucusu, 3 repo (3 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| OPF-Agentive-Platform | opf | Open Finance; Agent Orchestration; AI Data Controls | var | 79cdfdd | - | DOM-3, DOM-4, DOM-1 |
| OPF-Agentive-Platform-V3 | opf | Open Finance; Agent Orchestration; AI Data Controls | var | 4b5d375 | - | DOM-3, DOM-4, DOM-1 |
| OPF_Agentive_Platform_V4 | opf | Open Finance; Agent Orchestration; AI Data Controls | var | d173072 | - | DOM-3, DOM-4, DOM-1, DOM-2 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| OPF-Agentive-Platform | rest | POST | /api/fte/{role}/execute | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/AgentFteController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | POST | /api/fte/scrum/start | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/web/FteScrumController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | POST | /api/fte/scrum/{workflowId}/approve | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/web/FteScrumController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | POST | /internal/sca/consent | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | POST | /internal/sca/consent/{consentId}/authorise | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | DELETE | /internal/sca/consent/{consentId} | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | GET | /internal/sca/consent/{consentId} | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | POST | /internal/keycloak/provision | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/TppProvisioningController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | POST | /souq/tpps/apply | cognitive-layer/src/main/java/com/xbank/opf/cognitive/adapter/in/web/DeveloperPortalController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform | rest | GET | /open-banking/v3.1/aisp/accounts | cognitive-layer/src/main/java/com/xbank/opf/cognitive/adapter/in/web/OpenFinanceController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /api/fte/{role}/execute | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/AgentFteController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /api/fte/scrum/start | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/web/FteScrumController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /api/fte/scrum/{workflowId}/approve | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/web/FteScrumController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | openapi |  | OPF Agentive Platform V3 API | docs/api/opf-agentive-platform-v3-api-contract-v0.1.0-openapi-3.1.yaml | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /internal/sca/consent | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | GET | /internal/sca/consent/{consentId} | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /internal/sca/consent/{consentId}/authorize | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /internal/sca/consent/{consentId}/validate | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | DELETE | /internal/sca/consent/{consentId} | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /internal/keycloak/provision | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/TppProvisioningController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | POST | /souq/tpps/apply | cognitive-layer/src/main/java/com/xbank/opf/cognitive/adapter/in/web/DeveloperPortalController.java | not-routed (servis yerelde çalışmıyor) |
| OPF-Agentive-Platform-V3 | rest | GET | /open-banking/v3.1/aisp/accounts | cognitive-layer/src/main/java/com/xbank/opf/cognitive/adapter/in/web/OpenFinanceController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /api/fte/{role}/execute | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/AgentFteController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /api/fte/scrum/start | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/web/FteScrumController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /api/fte/scrum/{workflowId}/approve | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/web/FteScrumController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | GET | /internal/acl/v4/provider/accounts/{accountId} | anti-corruption-layer/src/main/java/com/xbank/opf/acl/infrastructure/adapter/in/web/ProviderAccountAclController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /internal/acl/v4/provider/payments | anti-corruption-layer/src/main/java/com/xbank/opf/acl/infrastructure/adapter/in/web/ProviderPaymentAclController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | openapi |  | OPF_Agentive_Platform_V4 API | docs/api/opf-agentive-platform-v4-api-contract-v0.1.0-openapi-3.1.yaml | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /internal/sca/consent | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | GET | /internal/sca/consent/{consentId} | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /internal/sca/consent/{consentId}/authorize | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /internal/sca/consent/{consentId}/validate | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | DELETE | /internal/sca/consent/{consentId} | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/ConsentController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | GET | /portal/sandbox/status | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/DeveloperPortalSandboxController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /portal/sandbox/tokens/simulate | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/DeveloperPortalSandboxController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | GET | /portal/sandbox/openapi | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/DeveloperPortalSandboxController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /internal/keycloak/provision | identity-access/party-data-service/src/main/java/com/xbank/opf/party/infrastructure/adapter/in/web/TppProvisioningController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | POST | /souq/tpps/apply | cognitive-layer/src/main/java/com/xbank/opf/cognitive/adapter/in/web/DeveloperPortalController.java | not-routed (servis yerelde çalışmıyor) |
| OPF_Agentive_Platform_V4 | rest | GET | /open-banking/v3.1/aisp/accounts | cognitive-layer/src/main/java/com/xbank/opf/cognitive/adapter/in/web/OpenFinanceController.java | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| OPF-Agentive-Platform | platform-dependency | MongoDB | database | outbound | mongodb | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | ai-patterns/pom.xml, identity-access/docker-compose.yml |
| OPF-Agentive-Platform | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | ai-patterns/pom.xml, ai-patterns/src/main/resources/application.yml |
| OPF-Agentive-Platform | platform-dependency | Temporal | workflow | outbound | grpc | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | ai-patterns/pom.xml, cognitive-layer/pom.xml |
| OPF-Agentive-Platform | platform-dependency | Keycloak/OIDC | identity | outbound | oidc | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | identity-access/docker-compose.yml, identity-access/party-data-service/pom.xml |
| OPF-Agentive-Platform | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | infrastructure/sandbox/docker-compose.yml |
| OPF-Agentive-Platform | platform-dependency | Redis | cache | outbound | redis | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | cognitive-layer/pom.xml, infrastructure/sandbox/docker-compose.yml |
| OPF-Agentive-Platform | platform-dependency | MCP SDK | mcp | both | mcp | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | opf-nebras-mcp-server/package.json |
| OPF-Agentive-Platform | external-system | auth.opf.xbank.com | external-http | outbound | https | external |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | opf-nebras-java-sdk/src/main/java/com/xbank/opf/sdk/security/ConsentManager.java |
| OPF-Agentive-Platform-V3 | platform-dependency | MongoDB | database | outbound | mongodb | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | ai-patterns/pom.xml, identity-access/docker-compose.yml |
| OPF-Agentive-Platform-V3 | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | ai-patterns/pom.xml, ai-patterns/src/main/resources/application.yml |
| OPF-Agentive-Platform-V3 | platform-dependency | Temporal | workflow | outbound | grpc | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | ai-patterns/pom.xml, cognitive-layer/pom.xml |
| OPF-Agentive-Platform-V3 | platform-dependency | Keycloak/OIDC | identity | outbound | oidc | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | identity-access/docker-compose.yml, identity-access/party-data-service/pom.xml |
| OPF-Agentive-Platform-V3 | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | infrastructure/sandbox/docker-compose.yml |
| OPF-Agentive-Platform-V3 | platform-dependency | Redis | cache | outbound | redis | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | cognitive-layer/pom.xml, infrastructure/sandbox/docker-compose.yml |
| OPF-Agentive-Platform-V3 | platform-dependency | MCP SDK | mcp | both | mcp | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | opf-nebras-mcp-server/package.json |
| OPF-Agentive-Platform-V3 | external-system | auth.opf.xbank.com | external-http | outbound | https | external |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1 | opf-nebras-java-sdk/src/main/java/com/xbank/opf/sdk/security/ConsentManager.java |
| OPF_Agentive_Platform_V4 | platform-dependency | MongoDB | database | outbound | mongodb | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | ai-patterns/pom.xml, identity-access/docker-compose.yml |
| OPF_Agentive_Platform_V4 | platform-dependency | Kafka | messaging | both | kafka | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | ai-patterns/pom.xml, ai-patterns/src/main/resources/application.yml |
| OPF_Agentive_Platform_V4 | platform-dependency | Temporal | workflow | outbound | grpc | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | ai-patterns/pom.xml, cognitive-layer/pom.xml |
| OPF_Agentive_Platform_V4 | platform-dependency | Keycloak/OIDC | identity | outbound | oidc | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | identity-access/docker-compose.yml, identity-access/party-data-service/pom.xml |
| OPF_Agentive_Platform_V4 | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | infrastructure/sandbox/docker-compose.yml |
| OPF_Agentive_Platform_V4 | platform-dependency | Redis | cache | outbound | redis | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | cognitive-layer/pom.xml, infrastructure/sandbox/docker-compose.yml |
| OPF_Agentive_Platform_V4 | platform-dependency | MCP SDK | mcp | both | mcp | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | opf-nebras-mcp-server/package.json |
| OPF_Agentive_Platform_V4 | external-system | auth.opf.xbank.com | external-http | outbound | https | external |  | Open Finance; Agent Orchestration; AI Data Controls | DOM-3, DOM-4, DOM-1, DOM-2 | opf-nebras-java-sdk/src/main/java/com/xbank/opf/sdk/security/ConsentManager.java |
| OPF-Agentive-Platform | event-channel | topic:fte.task.execute | messaging | inbound | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/AgentFteKafkaListener.java |
| OPF-Agentive-Platform | event-channel | topic:cbuae.openfinance.events | messaging | inbound | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/integration/adapter/in/AgentIngestionKafkaListener.java |
| OPF-Agentive-Platform-V3 | event-channel | topic:fte.task.execute | messaging | inbound | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/AgentFteKafkaListener.java |
| OPF-Agentive-Platform-V3 | event-channel | topic:cbuae.openfinance.events | messaging | inbound | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/integration/adapter/in/AgentIngestionKafkaListener.java |
| OPF-Agentive-Platform-V3 | event-channel | topic:opf.pisp.payment-commands | messaging | unknown | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | mediator-layer/src/main/java/com/xbank/opf/mediator/application/service/PaymentCommandService.java |
| OPF_Agentive_Platform_V4 | event-channel | topic:fte.task.execute | messaging | inbound | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/AgentFteKafkaListener.java |
| OPF_Agentive_Platform_V4 | event-channel | topic:cbuae.openfinance.events | messaging | inbound | kafka/async | unknown |  | Open Finance; Agent Orchestration; AI Data Controls | - | ai-patterns/src/main/java/com/xbank/opf/patterns/fte/integration/adapter/in/AgentIngestionKafkaListener.java |
| (çoklu) | product-dependency | product:xbank-agentive-framework | internal-product | outbound | evidence-link | xbank-agentive-framework | kod/CI/yapılandırma atfı | unknown | - | agent1/agent3-scoper/agent5-dora + OpenFinanceWorkflow, Agent3Scoper.java shared class names |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-opf-agent-1 | streamable-http | 7117 | /mcp/opf | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
