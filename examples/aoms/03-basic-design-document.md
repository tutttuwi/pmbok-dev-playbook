# Basic Design Document: AOMS — Aozora Online Order Management System (excerpt)

[English](03-basic-design-document.md) | [日本語](03-basic-design-document.ja.md)

> Filled-in example for the fictional AOMS project. Template: [basic-design-document.md](../../phases/03-basic-design/templates/basic-design-document.md).

| Item | Value |
|---|---|
| Document ID | AOMS-BD-001 |
| Version | 1.0 |
| Status | Approved |
| Author | Watanabe (Architect) |
| Reviewers | Yamamoto (Ops lead), Nakamura (Security lead), Kobayashi (QA lead), Mirai Systems lead engineer |
| Approver | Ito (Business owner) |
| Last updated | 2027-06-18 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-04-09 | Watanabe | Initial draft (context, containers, stack) |
| 0.5 | 2027-05-21 | Watanabe | ERP interface spec delayed (R-01): switched IF-001 to asynchronous messaging and added ERP mock (ADR-001) |
| 0.9 | 2027-06-04 | Watanabe | Added cache and autoscaling for morning peak (ADR-003); 34 review findings closed |
| 1.0 | 2027-06-18 | Watanabe | Baselined at G2 |

## 1. Introduction

### 1.1 Purpose and Scope

This document describes the overall architecture and cross-cutting design of AOMS (fictional). It covers the customer web front end, order API, integration with ERP and the carrier, batch jobs, and operations and migration approaches. Detailed screen, interface, and data designs are in separate documents. This excerpt shortens the function and batch lists.

### 1.2 Related Documents

| Document | Link |
|---|---|
| Requirements definition | [AOMS-REQ-001](02-requirements-definition.md) |
| Non-functional requirements | [AOMS-REQ-002](02-non-functional-requirements.md) |
| Screen specification | AOMS-BD-002 |
| Interface specification | AOMS-BD-003 (IF-001 to IF-005) |
| Data model | AOMS-BD-004 |
| Network design | [AOMS-BD-005](03-network-design.md) |
| Architecture decision records | [ADR-001](03-adr-001-async-erp-integration.md), ADR-002 (managed RDB), ADR-003 (cache and autoscaling) |

## 2. System Overview

### 2.1 System Context (C4 Level 1)

```mermaid
flowchart TB
    Customer["Customer user<br/>[Person]"]
    Staff["Sales-admin staff<br/>[Person]"]
    Sys["AOMS<br/>[Software system]"]
    ERP["ERP<br/>[External system, IT Division]"]
    Carrier["Carrier shipping API<br/>[External system, external company]"]
    SSO["Company SSO<br/>[External system]"]
    Mail["E-mail service<br/>[External system]"]
    Customer -- "Places, changes, tracks orders (HTTPS)" --> Sys
    Staff -- "Reviews exception orders (HTTPS)" --> Sys
    Sys -- "Sends orders IF-001 (message queue)" --> ERP
    Sys -- "Queries stock IF-002 (REST)" --> ERP
    ERP -- "Customer master IF-004 (daily file)" --> Sys
    Sys -- "Requests shipments, polls status IF-003 (REST)" --> Carrier
    Sys -- "Authenticates staff (OIDC)" --> SSO
    Sys -- "Sends notifications IF-005 (API)" --> Mail
```

### 2.2 Container View (C4 Level 2)

```mermaid
flowchart TB
    User["Customer and staff<br/>[Person]"]
    subgraph Boundary["AOMS"]
        Web["Web frontend<br/>[SPA, TypeScript, CDN]"]
        API["Order API<br/>[Kotlin, containers, autoscaling]"]
        Cache[("Cache<br/>[Redis]")]
        DB[("Order database<br/>[Managed PostgreSQL]")]
        MQ[["Order message queue"]]
        ErpWorker["ERP integration worker<br/>[Kotlin, container]"]
        ShipWorker["Shipment worker<br/>[Kotlin, container]"]
        Batch["Batch jobs<br/>[Scheduled containers]"]
    end
    ERP["ERP<br/>[External system]"]
    Carrier["Carrier API<br/>[External system]"]
    User -- "HTTPS" --> Web
    Web -- "JSON/HTTPS" --> API
    API -- "Read-through cache" --> Cache
    API -- "SQL" --> DB
    API -- "Outbox: publish order events" --> MQ
    MQ -- "Consume" --> ErpWorker
    ErpWorker -- "REST" --> ERP
    API -- "Stock inquiry (REST)" --> ERP
    MQ -- "Consume" --> ShipWorker
    ShipWorker -- "REST" --> Carrier
    Batch -- "SQL" --> DB
```

## 3. Architecture

### 3.1 Architecture Principles and Key Decisions

| Principle / decision | Description | ADR |
|---|---|---|
| Asynchronous integration with ERP | Order intake does not wait for ERP; orders are delivered through a queue with retries. Allowed building against an ERP mock while the spec was late. | [ADR-001](03-adr-001-async-erp-integration.md) |
| Managed relational database | Managed PostgreSQL with multi-zone standby and point-in-time recovery | ADR-002 |
| Cache and autoscaling for the morning peak | Product, price, and stock-status cache (TTL 60 s); API scales out on CPU and request rate from 07:30 | ADR-003 |
| Adapters for every external system | ERP, carrier, and e-mail are behind adapter interfaces (NFR-MA-01) | - |

### 3.2 Technology Stack

| Layer | Technology (example) | Version policy |
|---|---|---|
| Frontend | TypeScript SPA framework, served from CDN | LTS / supported versions only |
| Backend | Kotlin on the JVM, REST framework | LTS JVM; framework within support window |
| Database | Managed PostgreSQL; Redis cache | Major version supported for ≥ 3 years |
| Infrastructure | Company-approved cloud (Japan regions), managed container service, infrastructure as code | Modules pinned; monthly patch window |

### 3.3 Deployment and Environments

| Environment | Purpose | Scale | Data |
|---|---|---|---|
| Development | Developer integration; ERP and carrier mocks | Minimal | Synthetic |
| Integration | Integration and external integration tests (ERP test system, carrier sandbox) | Small | Synthetic + masked master |
| Staging | System, performance, and security tests; release rehearsal | Production-equivalent | Masked production-like |
| Production | Live service | Multi-zone | Real |

The production network is described in the [network design](03-network-design.md).

### 3.4 NFR Realization

| NFR ID | Target | Design approach | Evidence |
|---|---|---|---|
| NFR-PE-01 | Page p95 ≤ 2.0 s at peak | CDN for static assets; cache for product and stock status; paginated order list | Spike: p95 0.9 s at 200 virtual users (2027-05-27) |
| NFR-PE-02 | POST /orders p95 ≤ 1.0 s | Order saved locally, ERP call asynchronous (outbox) | Spike: p95 0.4 s |
| NFR-RE-02 | 99.5% in service hours | Multi-zone API and DB; ERP outage absorbed by queue | Platform SLA; failover test planned in phase 11 |
| NFR-RE-04 / 05 | RTO 4 h / RPO 15 min | Point-in-time recovery (5-minute log shipping); restore runbook | Restore rehearsal planned in phase 12 |
| NFR-SE-05 | Own-company data only | Tenant check in every repository query; object-level authorization tests | Security test plan AOMS-SEC-001 |

## 4. Function Design

| Function ID | Function | Related requirements | Screens | Interfaces | Batch |
|---|---|---|---|---|---|
| F-01 | Order entry with stock and cut-off check | FR-ORD-001, FR-ORD-003, FR-STK-001 | SCR-010, SCR-011 | IF-001, IF-002 | - |
| F-02 | Reorder from history or favorites | FR-ORD-002 | SCR-020 | IF-002 | - |
| F-03 | Order change and cancel | FR-ORD-004 | SCR-012 | IF-001 | - |
| F-04 | Shipment tracking | FR-SHP-001 | SCR-012 | IF-003 | BAT-002 |
| F-05 | Exception order review | FR-ADM-001 | SCR-101 | IF-001, IF-005 | - |
| F-06 | Company and user administration | FR-USR-001 | SCR-102 | IF-005 | BAT-001 |

## 5. Batch and Report Design

| ID | Name | Trigger / schedule | Input | Output | Max duration |
|---|---|---|---|---|---|
| BAT-001 | Customer master import (IF-004) | Daily 05:00 | ERP customer file | Company table | 20 min (must end before 06:00) |
| BAT-002 | Shipment status polling (IF-003) | Every 10 min, 06:00–22:00 | Carrier API | Shipment table | 3 min |
| BAT-003 | Daily order summary (RP-001) | Daily 22:30 | Order DB | Summary report (CSV) | 15 min |

## 6. Cross-Cutting Design

### 6.1 Authentication and Authorization

| Role | Description | Main permissions |
|---|---|---|
| CUSTOMER | Customer user | Create, change, view own company's orders |
| CUSTOMER_ADMIN | Customer company administrator | CUSTOMER permissions + manage own company's users |
| SALES_ADMIN | Sales-admin staff (company SSO + MFA) | View all orders; approve, correct, reject exceptions |
| SYS_ADMIN | IT Operations (company SSO + MFA) | Configuration (cut-off time, thresholds); no order editing |

### 6.2 Error Handling and Messages

Message IDs use `AOMS-<area>-<type><nnn>` (for example `AOMS-ORD-E012`). Business errors (validation, cut-off passed) return 4xx with a user message; system errors return 5xx with a request ID and no internal details. Calls to ERP and the carrier retry three times with exponential backoff. The browser sends an `Idempotency-Key` header with every order submission so that a resubmitted order is not registered twice; ERP messages carry the order number and revision so the ERP side can discard duplicates.

### 6.3 Logging and Audit

| Log type | Content | Retention | Destination |
|---|---|---|---|
| Application log | Request ID, level, message (no personal data) | 90 days | Log platform |
| Audit log | User, timestamp, operation, target, result | 7 years | Tamper-evident storage |
| Integration log | Message ID, idempotency key, status, retries | 1 year | Log platform |

### 6.4 Security Design

Data classification: order and customer data are "confidential". Encryption: TLS 1.2+ in transit; database, backups, and queue encrypted at rest. Secrets are held in the platform secret manager and rotated every 90 days. Input is validated against the OpenAPI schema at the API boundary. Verification follows OWASP ASVS Level 2; the mapping is kept in the security test plan.

## 7. Operations Design Approach

| Area | Approach |
|---|---|
| Monitoring | SLO alerts on availability and p95 latency; queue depth and consumer lag alerts (> 100 messages or > 5 min) |
| Job scheduling | Managed scheduler; BAT-001 must finish before service start at 06:00 |
| Backup / restore | Daily snapshot + point-in-time recovery, 35 days |
| Release | Blue-green deployment outside service hours with automated rollback |

## 8. Migration Approach

| Item | Approach |
|---|---|
| Data migration | Load companies from ERP master; create users and favorites from sales-admin lists; reconcile counts 100% |
| Cutover | Sunday 2028-01-09 in the ERP maintenance window; rehearse twice in staging |
| Fallback | Fax / phone ordering continues in parallel during hypercare; if go-live criteria fail, AOMS stays closed and customers keep ordering by fax |

## 9. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-BD-01 | Final ERP message schema version (mock based on draft v0.8) | Watanabe / ERP team | 2027-07-16 |
| OI-BD-02 | Carrier sandbox rate limit too low for performance test; use stub in phase 09 | Kobayashi | 2027-09-30 |

## 10. Approval

| Role | Name | Date |
|---|---|---|
| Business owner | Ito | 2027-06-18 |
| Architect | Watanabe | 2027-06-18 |
