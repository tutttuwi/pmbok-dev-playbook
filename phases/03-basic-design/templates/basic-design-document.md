# Basic Design Document: {{SYSTEM_NAME}}

[English](basic-design-document.md) | [日本語](basic-design-document.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-BD-001 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | |
| Reviewers | |
| Approver | |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Introduction

> 📝 **Guidance:** This is the master document of basic design. It describes the overall architecture and cross-cutting design, and links to the detailed basic-design artifacts (screens, interfaces, data model, ADRs). Keep it readable for the business owner: put technical depth in the linked documents.

### 1.1 Purpose and Scope

{{PURPOSE_AND_SCOPE}}

### 1.2 Related Documents

| Document | Link |
|---|---|
| Requirements definition | [requirements-definition.md](../../02-requirements/templates/requirements-definition.md) |
| Non-functional requirements | [non-functional-requirements.md](../../02-requirements/templates/non-functional-requirements.md) |
| Screen specification | [screen-specification.md](screen-specification.md) |
| Interface specification | [interface-specification.md](interface-specification.md) |
| Data model | [data-model.md](data-model.md) |
| Network design | [network-design.md](network-design.md) |
| Architecture decision records | [architecture-decision-record.md](architecture-decision-record.md) |

## 2. System Overview

### 2.1 System Context (C4 Level 1)

> 📝 **Guidance:** Show the system as one box, its users, and the external systems it depends on. Label each relationship with its purpose.

```mermaid
flowchart TB
    Customer["Corporate customer<br/>[Person]"]
    Staff["Sales admin staff<br/>[Person]"]
    Sys["{{SYSTEM_NAME}}<br/>[Software system]"]
    ERP["ERP<br/>[External system]"]
    IdP["Identity provider<br/>[External system]"]
    Mail["Email service<br/>[External system]"]
    Customer -- "Places and tracks orders (HTTPS)" --> Sys
    Staff -- "Approves exceptions (HTTPS)" --> Sys
    Sys -- "Sends orders, queries stock (REST)" --> ERP
    Sys -- "Authenticates users (OIDC)" --> IdP
    Sys -- "Sends notifications (SMTP API)" --> Mail
```

### 2.2 Container View (C4 Level 2)

> 📝 **Guidance:** Show deployable/runnable units (web app, API, database, queue, batch) with technology and the protocols between them.

```mermaid
flowchart TB
    User["Users<br/>[Person]"]
    subgraph Boundary["{{SYSTEM_NAME}}"]
        Web["Web frontend<br/>[SPA, TypeScript]"]
        API["Order API<br/>[Container: REST service]"]
        Worker["Integration worker<br/>[Container: async jobs]"]
        DB[("Order database<br/>[Relational DB]")]
        MQ[["Message queue"]]
        Batch["Batch jobs<br/>[Scheduled containers]"]
    end
    ERP["ERP<br/>[External system]"]
    User -- "HTTPS" --> Web
    Web -- "JSON/HTTPS" --> API
    API -- "SQL" --> DB
    API -- "Publish order events" --> MQ
    MQ -- "Consume" --> Worker
    Worker -- "REST" --> ERP
    Batch -- "SQL" --> DB
```

## 3. Architecture

### 3.1 Architecture Principles and Key Decisions

| Principle / decision | Description | ADR |
|---|---|---|
| Asynchronous integration with ERP | Decouple customer response time from ERP availability | ADR-001 |
| Managed relational database | Reduce operations effort; built-in backup and multi-zone | ADR-002 |

### 3.2 Technology Stack

| Layer | Technology (example) | Version policy |
|---|---|---|
| Frontend | {{FRAMEWORK}} | LTS / supported versions only |
| Backend | {{LANGUAGE_FRAMEWORK}} | |
| Database | {{RDBMS}} | |
| Infrastructure | {{CLOUD_OR_ONPREM}}, infrastructure as code | |

### 3.3 Deployment and Environments

| Environment | Purpose | Scale | Data |
|---|---|---|---|
| Development | Developer integration | Minimal | Synthetic |
| Staging | Integration, system, performance tests | Production-equivalent | Masked production-like |
| Production | Live service | Multi-zone | Real |

See the [network design](network-design.md) for network diagrams, subnets, and allowed communication flows.

### 3.4 NFR Realization

> 📝 **Guidance:** For each critical NFR, explain how the design achieves it and what evidence supports it.

| NFR ID | Target | Design approach | Evidence |
|---|---|---|---|
| NFR-PE-01 | p95 ≤ 2 s | Stateless API with autoscaling; product cache | Spike result: p95 0.8 s at 100 req/s |
| NFR-RE-04 | RTO 1 h | Multi-zone deployment, automated failover | Vendor SLA, failover rehearsal plan |

## 4. Function Design

| Function ID | Function | Related requirements | Screens | Interfaces | Batch |
|---|---|---|---|---|---|
| F-01 | Order registration | FR-001, FR-002 | SCR-010, SCR-011 | IF-002 | - |
| F-02 | Order approval | FR-003 | SCR-030 | - | - |
| F-03 | Daily order summary | RP-001 | - | - | BAT-001 |

## 5. Batch and Report Design

| ID | Name | Trigger / schedule | Input | Output | Max duration |
|---|---|---|---|---|---|
| BAT-001 | Daily order summary | Daily 01:00 | Order DB | Summary report (CSV) | 30 min |

## 6. Cross-Cutting Design

### 6.1 Authentication and Authorization

| Role | Description | Main permissions |
|---|---|---|
| CUSTOMER | Corporate customer user | Create/view own company's orders |
| SALES_ADMIN | Internal staff | View all orders, approve exceptions |

### 6.2 Error Handling and Messages

{{ERROR_HANDLING_POLICY}} (message ID scheme, user vs. system errors, retry policy)

### 6.3 Logging and Audit

| Log type | Content | Retention | Destination |
|---|---|---|---|
| Application log | Request ID, level, message (no personal data) | 90 days | Log platform |
| Audit log | User, timestamp, operation, target, result | 1 year | Tamper-evident storage |

### 6.4 Security Design

{{SECURITY_CONTROLS}} (data classification, encryption, secrets management, input validation policy, ASVS mapping)

## 7. Operations Design Approach

| Area | Approach |
|---|---|
| Monitoring | SLO-based alerting on availability and latency |
| Job scheduling | Managed scheduler; job dependency defined in BAT list |
| Backup / restore | Daily snapshot + point-in-time recovery, 35 days |
| Release | Blue-green deployment with automated rollback |

## 8. Migration Approach

| Item | Approach |
|---|---|
| Data migration | Extract from legacy, transform, load; reconcile counts and totals |
| Cutover | Weekend big-bang; rehearse twice |
| Fallback | Revert DNS to legacy within 2 hours if go/no-go criteria fail |

## 9. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-BD-01 | {{ISSUE}} | {{NAME}} | YYYY-MM-DD |

## 10. Approval

| Role | Name | Date |
|---|---|---|
| Business owner | | |
| Architect | | |
