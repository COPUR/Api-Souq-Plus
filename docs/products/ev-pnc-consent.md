# EV PnC Consent

Tribe: **EV PnC Tribe** · Sahip squad: consent · NFR sınıfı: **kritik** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: PRD-22 (to-do), PRD-23 (in-progress), PRD-24 (in-progress), PRD-25 (in-progress), PRD-26 (in-progress), PRD-27 (to-do), PRD-28 (in-progress), PRD-29 (to-do), PRD-30 (in-progress)  
Kaneo domain kartları: DOM-10 Consent (EV_PnC_Consent_ family: registry, decision), DOM-17 [TRIBE-MAP] Domain → squad → repo → feature haritası

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/ev-pnc-consent` · MCP: `http://127.0.0.1:8800/mcp/consent`

Sayılar: 31 API (asyncapi 1, openapi 1, rest 29), 25 entegrasyon, 1 MCP sunucusu, 9 repo (6 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| EV_PnC_Consent_audit | consent | unknown | planlı / GitHub’da yok | unknown | PRD-22 | DOM-17, DOM-10 |
| EV_PnC_Consent_contracts | consent | Consent Contracts | var | de3297d | PRD-23 | DOM-17, DOM-10 |
| EV_PnC_Consent_decision | consent | Consent Decision (PDP) | var | fef9bf6 | PRD-24 | DOM-17, DOM-10 |
| EV_PnC_Consent_docs | consent | Architecture & Governance | var | 9e53d08 | PRD-25 | DOM-17, DOM-10 |
| EV_PnC_Consent_infra | consent | Platform Infrastructure | var | 9eb3fba | PRD-26 | DOM-17, DOM-10 |
| EV_PnC_Consent_notices | consent | unknown | planlı / GitHub’da yok | unknown | PRD-27 | DOM-17, DOM-10 |
| EV_PnC_Consent_registry | consent | Consent Registry | var | 5d32cfd | PRD-28 | DOM-17, DOM-10 |
| EV_PnC_Consent_tenant-portal | consent | unknown | planlı / GitHub’da yok | unknown | PRD-29 | DOM-17, DOM-10 |
| EV_PnC_Consent_testkit | consent | Test & Simulation | var | 66ffb59 | PRD-30 | DOM-17, DOM-10 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| EV_PnC_Consent_contracts | asyncapi |  | EV Owners Roaming Consent Events | asyncapi/roaming-consent-events-v1.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_contracts | openapi |  | EV Owners Roaming Consent API | openapi/consent-v1.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_decision | rest | POST | /v1/projections/grants | src/main/java/com/evpnc/consent/decision/api/ProjectionController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_decision | rest | POST | /v1/projections/safeguards | src/main/java/com/evpnc/consent/decision/api/ProjectionController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_decision | rest | POST | /v1/decisions:evaluate | src/main/java/com/evpnc/consent/decision/api/DecisionController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/grants/{grantId}/receipt | src/main/java/com/evpnc/consent/registry/receipts/ReceiptController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/grants/{grantId}/receipts | src/main/java/com/evpnc/consent/registry/receipts/ReceiptController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/grants/{grantId} | src/main/java/com/evpnc/consent/registry/grants/GrantController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/grants/{grantId}/revoke | src/main/java/com/evpnc/consent/registry/grants/GrantController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/grants | src/main/java/com/evpnc/consent/registry/grants/GrantController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/grants | src/main/java/com/evpnc/consent/registry/grants/GrantController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/safeguards/{hubId} | src/main/java/com/evpnc/consent/registry/safeguards/SafeguardController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/safeguards/{hubId}/revoke | src/main/java/com/evpnc/consent/registry/safeguards/SafeguardController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/safeguards | src/main/java/com/evpnc/consent/registry/safeguards/SafeguardController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/safeguards | src/main/java/com/evpnc/consent/registry/safeguards/SafeguardController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/notices/{noticeId} | src/main/java/com/evpnc/consent/registry/notices/NoticeController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/notices | src/main/java/com/evpnc/consent/registry/notices/NoticeController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/notices | src/main/java/com/evpnc/consent/registry/notices/NoticeController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/rights/requests/{requestId} | src/main/java/com/evpnc/consent/registry/rights/RightsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/rights/requests/{requestId}/resolve | src/main/java/com/evpnc/consent/registry/rights/RightsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/rights/requests | src/main/java/com/evpnc/consent/registry/rights/RightsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/rights/requests | src/main/java/com/evpnc/consent/registry/rights/RightsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/propagation/tasks | src/main/java/com/evpnc/consent/registry/propagation/PropagationController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/propagation/dispatch | src/main/java/com/evpnc/consent/registry/propagation/PropagationController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/propagation/tasks/{taskId}/ack | src/main/java/com/evpnc/consent/registry/propagation/PropagationController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/decisions/evaluate | src/main/java/com/evpnc/consent/registry/decision/DecisionController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/decisions/audit | src/main/java/com/evpnc/consent/registry/decision/DecisionController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/catalogue/hubs | src/main/java/com/evpnc/consent/registry/catalogue/CatalogueController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/catalogue/hubs | src/main/java/com/evpnc/consent/registry/catalogue/CatalogueController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | GET | /api/v1/catalogue/purposes | src/main/java/com/evpnc/consent/registry/catalogue/CatalogueController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PnC_Consent_registry | rest | POST | /api/v1/catalogue/purposes | src/main/java/com/evpnc/consent/registry/catalogue/CatalogueController.java | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| EV_PnC_Consent_decision | external-system | errors.evpnc.org | external-http | outbound | https | external |  | Consent Decision (PDP) | DOM-17, DOM-10 | src/main/java/com/evpnc/consent/decision/api/DecisionExceptionHandler.java |
| EV_PnC_Consent_contracts | event-channel | topic:roamingGrantChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:safeguardChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:noticePublished | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:rightsRequestChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:revocationPropagationChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:grantEventLogged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:decisionLogged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishRoamingGrantActive | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishRoamingGrantRevoked | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishSafeguardChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeRoamingGrantChanges | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeSafeguardChanges | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishNoticePublished | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeNoticePublished | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishRightsRequestChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeRightsRequestChanges | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishRevocationPropagationChanged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeRevocationPropagationChanges | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishGrantEventLogged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeGrantEventLogged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:publishDecisionLogged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_contracts | event-channel | topic:consumeDecisionLogged | messaging | unknown | asyncapi | unknown |  | Consent Contracts | - | asyncapi/roaming-consent-events-v1.yaml |
| EV_PnC_Consent_decision | event-channel | topic:ev.consent.decision-logged.v1 | messaging | unknown | kafka/async | unknown |  | Consent Decision (PDP) | - | src/main/java/com/evpnc/consent/decision/model/DecisionLoggedEvent.java |
| (çoklu) | product-dependency | product:ev-pnc-platform | internal-product | outbound | evidence-link/name-ref/url-ref | ev-pnc-platform | kod/CI/yapılandırma atfı | unknown | - | BACKLOG.md, CLAUDE.md |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-consent-agent-1 | streamable-http | 7102 | /mcp/consent | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
