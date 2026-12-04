# Ürünler arası bağımlılık grafiği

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
