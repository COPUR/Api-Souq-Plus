# EV PnC Platform

Tribe: **EV PnC Tribe** · Sahip squad: navigation, roaming, telemetry, platform, invoicing, payments, security · NFR sınıfı: **kritik** · Yaşam döngüsü: development · Ortam: local (Mac, Docker Desktop)

Kaneo ürün kartları: PRD-1 (to-do), PRD-2 (in-progress), PRD-3 (in-progress), PRD-4 (in-progress), PRD-5 (in-progress), PRD-6 (in-progress), PRD-7 (in-review), PRD-8 (in-review), PRD-9 (to-do), PRD-10 (to-do), PRD-11 (to-do), PRD-12 (in-progress), PRD-13 (in-progress), PRD-14 (in-progress), PRD-15 (in-progress), PRD-16 (in-progress), PRD-17 (to-do), PRD-18 (to-do), PRD-19 (to-do), PRD-20 (in-progress), PRD-21 (in-progress)  
Kaneo domain kartları: DOM-11 eMSP / OCPI server, DOM-16 DDD dokümanında domain'i olmayan repolar (platform ve kanallar), DOM-13 OCPI model (Published Language / shared kernel), DOM-14 Invoicing, DOM-12 Roaming hubs (hub-gateway adapters, hub-contracts), DOM-8 Telemetry (charger data foundation), DOM-9 Pilot analytics (corridor KPIs), DOM-5 Payments orchestration, DOM-4 Pricing (effective price, ADR-0006 guest formula), DOM-3 Policy engine (driver policies), DOM-6 Plug&Charge and vehicle-identity, DOM-7 Loyalty (incl. customer-profile module), DOM-1 Corridor planning (planner, energy-profile, queue prediction), DOM-17 [TRIBE-MAP] Domain → squad → repo → feature haritası

Gateway: kayıt API `GET http://127.0.0.1:8800/registry/ev-pnc-platform` · MCP: `http://127.0.0.1:8800/mcp/navigation`, `http://127.0.0.1:8800/mcp/roaming`, `http://127.0.0.1:8800/mcp/telemetry`, `http://127.0.0.1:8800/mcp/platform`, `http://127.0.0.1:8800/mcp/invoicing`, `http://127.0.0.1:8800/mcp/payments`, `http://127.0.0.1:8800/mcp/security`

Sayılar: 45 API (openapi 8, asyncapi 4, rest 33), 19 entegrasyon, 7 MCP sunucusu, 21 repo (14 mevcut)

## Repolar

| Repo | Squad | Domain | Durum | Taranan commit | Ürün kartı | Domain kartları |
|---|---|---|---|---|---|---|
| EV_PNC_api-gateway | platform | unknown | planlı / GitHub’da yok | unknown | PRD-1 | DOM-17, DOM-16 |
| EV_PNC_docs | platform | Architecture & Governance | var | 1529ef3 | PRD-2 | DOM-17, DOM-16 |
| EV_PNC_hub-contracts | roaming | Roaming Hub Integration | var | c0c42d9 | PRD-3 | DOM-17, DOM-12 |
| EV_PNC_hub-gateway | roaming | Roaming Hub Integration | var | c834fce | PRD-4 | DOM-17, DOM-12 |
| EV_PNC_infra | platform | Platform Infrastructure | var | 8d2b54e | PRD-5 | DOM-17, DOM-16 |
| EV_PNC_infra-modules | platform | Platform Infrastructure | var | f00e29f | PRD-6 | DOM-17, DOM-16 |
| EV_PNC_invoicing | invoicing | Invoicing | var | b6bb6d1 | PRD-7 | DOM-17, DOM-14 |
| EV_PNC_loyalty | unknown | Loyalty | var | 1ec7d58 | PRD-8 | DOM-17, DOM-7 |
| EV_PNC_mobile | navigation | unknown | planlı / GitHub’da yok | unknown | PRD-9 | DOM-17, DOM-16 |
| EV_PNC_national-consent | consent | unknown | planlı / GitHub’da yok | unknown | PRD-10 | DOM-17, DOM-16 |
| EV_PNC_national-data | telemetry | unknown | planlı / GitHub’da yok | unknown | PRD-11 | DOM-17, DOM-16 |
| EV_PNC_ocpi-emsp | roaming | Roaming Hub Integration (OCPI eMSP) | var | c96f957 | PRD-12 | DOM-17, DOM-11 |
| EV_PNC_ocpi-model | roaming | Shared Kernel (canonical OCPI model) | var | 4877a05 | PRD-13 | DOM-17, DOM-13 |
| EV_PNC_payments | payments | Payments | var | 1194bd0 | PRD-14 | DOM-17, DOM-5 |
| EV_PNC_pilot-analytics | telemetry | Pilot Analytics | var | ce31fe3 | PRD-15 | DOM-17, DOM-9 |
| EV_PNC_planner | navigation | Trip Planning | var | a9d5b9b | PRD-16 | DOM-1, DOM-17 |
| EV_PNC_plugcharge | payments | unknown | planlı / GitHub’da yok | unknown | PRD-17 | DOM-17, DOM-6 |
| EV_PNC_policy-engine | payments | unknown | planlı / GitHub’da yok | unknown | PRD-18 | DOM-17, DOM-3 |
| EV_PNC_pricing | payments | unknown | planlı / GitHub’da yok | unknown | PRD-19 | DOM-17, DOM-4 |
| EV_PNC_simulator | platform | Test & Simulation | var | 9c46fb9 | PRD-20 | DOM-17, DOM-16 |
| EV_PNC_telemetry | telemetry | Charger Telemetry | var | 98e3770 | PRD-21 | DOM-17, DOM-8 |


## 1. API’ler

| Repo | Tür | Metot | Yol / ad | Dosya | Gateway |
|---|---|---|---|---|---|
| EV_PNC_hub-contracts | openapi |  | OICP 2.3 EMP (pinned subset) | _sources/hubject-oicp-2.3-emp.openapi.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | CCP Interface Description | _sources/hubject-opcp-ccp.mo.openapi.json | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | CPS Interface Description | _sources/hubject-opcp-cps.mo.openapi.json | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | OICP 2.3 CPO (pinned subset) | _sources/hubject-oicp-2.3-cpo.openapi.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | RCP Interface Description | _sources/hubject-opcp-rcp.mo.openapi.json | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | PCP Interface Description | _sources/hubject-opcp-pcp.mo.openapi.json | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | Webhooks Interface Description | _sources/hubject-opcp-webhooks.mo.openapi.json | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | openapi |  | EST | _sources/hubject-opcp-est.mo.openapi.json | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | asyncapi |  | GIREVE Trust Platform (PNCP) webhooks, eMSP view | profiles/gireve-pncp-events.asyncapi.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-contracts | asyncapi |  | Hubject OPCP webhook events (eMSP / MO receiver) | profiles/hubject-opcp-events.asyncapi.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-gateway | asyncapi |  | Hubject OPCP webhook events (eMSP / MO receiver) | hub-hubject/bin/main/profiles/hubject-opcp-events.asyncapi.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_hub-gateway | asyncapi |  | GIREVE Trust Platform (PNCP) webhooks, eMSP view | hub-gireve/bin/main/profiles/gireve-pncp-events.asyncapi.yaml | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PUT | /ocpi/2.2.1/tariffs/{countryCode}/{partyId}/{tariffId} | src/main/java/com/evpnc/ocpi/emsp/modules/tariffs/TariffRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/tariffs/{countryCode}/{partyId}/{tariffId} | src/main/java/com/evpnc/ocpi/emsp/modules/tariffs/TariffRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | DELETE | /ocpi/2.2.1/tariffs/{countryCode}/{partyId}/{tariffId} | src/main/java/com/evpnc/ocpi/emsp/modules/tariffs/TariffRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/versions | src/main/java/com/evpnc/ocpi/emsp/modules/versions/VersionsRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1 | src/main/java/com/evpnc/ocpi/emsp/modules/versions/VersionsRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | POST | /ocpi/2.2.1/cdrs | src/main/java/com/evpnc/ocpi/emsp/modules/cdrs/CdrRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/cdrs/{countryCode}/{partyId}/{cdrId} | src/main/java/com/evpnc/ocpi/emsp/modules/cdrs/CdrRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PUT | /ocpi/2.2.1/sessions/{countryCode}/{partyId}/{sessionId} | src/main/java/com/evpnc/ocpi/emsp/modules/sessions/SessionRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PATCH | /ocpi/2.2.1/sessions/{countryCode}/{partyId}/{sessionId} | src/main/java/com/evpnc/ocpi/emsp/modules/sessions/SessionRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/sessions/{countryCode}/{partyId}/{sessionId} | src/main/java/com/evpnc/ocpi/emsp/modules/sessions/SessionRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PUT | /ocpi/2.2.1/locations/{countryCode}/{partyId}/{locationId} | src/main/java/com/evpnc/ocpi/emsp/modules/locations/LocationRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PATCH | /ocpi/2.2.1/locations/{countryCode}/{partyId}/{locationId} | src/main/java/com/evpnc/ocpi/emsp/modules/locations/LocationRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PATCH | /ocpi/2.2.1/locations/{countryCode}/{partyId}/{locationId}/{evseUid} | src/main/java/com/evpnc/ocpi/emsp/modules/locations/LocationRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/locations/{countryCode}/{partyId}/{locationId} | src/main/java/com/evpnc/ocpi/emsp/modules/locations/LocationRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/locations/{countryCode}/{partyId}/{locationId}/{evseUid} | src/main/java/com/evpnc/ocpi/emsp/modules/locations/LocationRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | POST | /ocpi/2.2.1/tokens/{tokenUid}/authorize | src/main/java/com/evpnc/ocpi/emsp/modules/authorize/AuthorizeRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | POST | /ocpi/2.2.1/authorize | src/main/java/com/evpnc/ocpi/emsp/modules/authorize/AuthorizeRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | POST | /ocpi/2.2.1/commands/{command}/{uid} | src/main/java/com/evpnc/ocpi/emsp/modules/commands/CommandRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/commands/{uid} | src/main/java/com/evpnc/ocpi/emsp/modules/commands/CommandRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/tokens | src/main/java/com/evpnc/ocpi/emsp/modules/tokens/TokenRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/tokens/{countryCode}/{partyId}/{tokenUid} | src/main/java/com/evpnc/ocpi/emsp/modules/tokens/TokenRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | GET | /ocpi/2.2.1/credentials | src/main/java/com/evpnc/ocpi/emsp/modules/credentials/CredentialsRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | POST | /ocpi/2.2.1/credentials | src/main/java/com/evpnc/ocpi/emsp/modules/credentials/CredentialsRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | PUT | /ocpi/2.2.1/credentials | src/main/java/com/evpnc/ocpi/emsp/modules/credentials/CredentialsRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_ocpi-emsp | rest | DELETE | /ocpi/2.2.1/credentials | src/main/java/com/evpnc/ocpi/emsp/modules/credentials/CredentialsRoutes.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_pilot-analytics | rest | POST | /api/v1/pilot/kpis | src/main/java/com/evpnc/pilotanalytics/adapter/PilotAnalyticsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_pilot-analytics | rest | POST | /api/v1/pilot/price-sheet | src/main/java/com/evpnc/pilotanalytics/adapter/PilotAnalyticsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_pilot-analytics | rest | POST | /api/v1/pilot/dashboard | src/main/java/com/evpnc/pilotanalytics/adapter/PilotAnalyticsController.java | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_simulator | rest | ANY | /ocpi/versions | internal/gireve/gireve_test.go | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_simulator | rest | ANY | /ocpi/2.2.1 | internal/gireve/gireve_test.go | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_simulator | rest | ANY | /ocpi/2.2.1/credentials | internal/gireve/gireve_test.go | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_simulator | rest | ANY | /ocpi/2.2.1/tokens/ | internal/gireve/gireve_test.go | not-routed (servis yerelde çalışmıyor) |
| EV_PNC_simulator | rest | ANY | / | internal/gireve/gireve_test.go | not-routed (servis yerelde çalışmıyor) |


## 2. Entegrasyon noktaları

| Repo | Tür | Hedef | Kategori | Yön | Protokol | Sahip | Güç | Domain | Kart | Kanıt |
|---|---|---|---|---|---|---|---|---|---|---|
| EV_PNC_hub-contracts | external-system | service-qa.hubject.com | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | _sources/hubject-oicp-2.3-emp.openapi.yaml |
| EV_PNC_hub-contracts | external-system | service.hubject.com | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | _sources/hubject-oicp-2.3-emp.openapi.yaml |
| EV_PNC_hub-contracts | external-system | www.meteringexample1234.com | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | _sources/hubject-oicp-2.3-emp.openapi.yaml |
| EV_PNC_hub-contracts | external-system | www.e-clearing.net | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | profiles/e-clearing-echx-ocpi-2.2.1.profile.yaml |
| EV_PNC_hub-contracts | external-system | echs.e-clearing.net | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | profiles/e-clearing-ochp-1.4-emsp.reference.yaml |
| EV_PNC_hub-contracts | external-system | echs-q.e-clearing.net | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | profiles/e-clearing-ochp-1.4-emsp.reference.yaml |
| EV_PNC_hub-contracts | external-system | www.gireve.com | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | profiles/gireve-ocpi-2.2.1.profile.yaml |
| EV_PNC_hub-contracts | external-system | gireve-apis.stoplight.io | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | profiles/gireve-pncp-1.2.0.profile.yaml |
| EV_PNC_hub-gateway | external-system | www.gireve.com | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | hub-core/bin/main/profiles/ocpi-2.3.0-to-2.2.1.conversion.yaml |
| EV_PNC_hub-gateway | external-system | gireve-apis.stoplight.io | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | hub-gireve/bin/main/profiles/gireve-pncp-1.2.0.profile 2.yaml |
| EV_PNC_hub-gateway | external-system | www.e-clearing.net | external-http | outbound | https | external |  | Roaming Hub Integration | DOM-17, DOM-12 | hub-echx/bin/main/profiles/e-clearing-echx-ocpi-2.2.1.profile.yaml |
| EV_PNC_infra-modules | external-system | api.anthropic.com | external-http | outbound | https | external |  | Platform Infrastructure | DOM-17, DOM-16 | internal/reviewer/review.go |
| EV_PNC_ocpi-emsp | platform-dependency | PostgreSQL | database | outbound | postgresql | unknown |  | Roaming Hub Integration (OCPI eMSP) | DOM-17, DOM-11 | build.gradle, src/main/resources/application.properties |
| EV_PNC_ocpi-emsp | platform-dependency | OCPI/OCPP | external-protocol | both | https | unknown |  | Roaming Hub Integration (OCPI eMSP) | DOM-17, DOM-11 | build.gradle, settings.gradle |
| EV_PNC_ocpi-model | platform-dependency | OCPI/OCPP | external-protocol | both | https | unknown |  | Shared Kernel (canonical OCPI model) | DOM-17, DOM-13 | generated/java/settings.gradle |
| EV_PNC_pilot-analytics | platform-dependency | Prometheus/OpenTelemetry | observability | outbound | http | unknown |  | Pilot Analytics | DOM-17, DOM-9 | bin/main/application.yaml, src/main/resources/application.yaml |
| EV_PNC_hub-contracts | event-channel | topic:pcid-emaid-events | messaging | unknown | asyncapi | unknown |  | Roaming Hub Integration | - | profiles/hubject-opcp-events.asyncapi.yaml |
| EV_PNC_hub-gateway | event-channel | topic:pcid-emaid-events | messaging | unknown | asyncapi | unknown |  | Roaming Hub Integration | - | hub-hubject/bin/main/profiles/hubject-opcp-events.asyncapi.yaml |
| (çoklu) | product-dependency | product:ev-pnc-consent | internal-product | outbound | name-ref/url-ref | ev-pnc-consent | kod/CI/yapılandırma atfı | unknown | - | CLAUDE.md, README.md |


## 3. MCP sunucuları

| Ad | Taşıma | Port | Gateway yolu | Sunucu | Sağlık | Araç | Araç listesi |
|---|---|---|---|---|---|---|---|
| agent-squads-mcp-navigation-agent-1 | streamable-http | 7101 | /mcp/navigation | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
| agent-squads-mcp-roaming-agent-1 | streamable-http | 7103 | /mcp/roaming | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
| agent-squads-mcp-telemetry-agent-1 | streamable-http | 7104 | /mcp/telemetry | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
| agent-squads-mcp-platform-agent-1 | streamable-http | 7105 | /mcp/platform | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
| agent-squads-mcp-invoicing-agent-1 | streamable-http | 7106 | /mcp/invoicing | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
| agent-squads-mcp-payments-agent-1 | streamable-http | 7107 | /mcp/payments | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
| agent-squads-mcp-security-agent-1 | streamable-http | 7108 | /mcp/security | kaneo-mcp 0.1.14 | up | 41 | whoami, list_workspaces, list_projects, get_project, create_project, update_project, list_tasks, get_task, get_task_by_ticket_id, create_task, duplicate_task, update_task, move_task, update_task_status, list_task_comments, create_task_comment, update_task_comment, delete_task_comment, list_workspace_labels, create_label, attach_label_to_task, detach_label_from_task, create_task_relation, get_task_relations, delete_task_relation, delete_label, list_workspace_members, search, list_project_columns, list_project_custom_fields, get_task_custom_field_values, set_task_custom_field_value, delete_task, update_task_assignee, update_task_due_date, list_task_time_entries, get_time_entry, create_time_entry, update_time_entry, list_task_activity, list_notifications |
