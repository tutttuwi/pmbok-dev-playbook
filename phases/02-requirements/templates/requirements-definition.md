# Requirements Definition: {{SYSTEM_NAME}}

[English](requirements-definition.md) | [日本語](requirements-definition.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REQ-001 |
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

> 📝 **Guidance:** State the purpose of this document, its audience (business owner, designers, testers), and related documents. Non-functional requirements are defined separately in [non-functional-requirements.md](non-functional-requirements.md).

### 1.1 Purpose and Scope

{{PURPOSE_AND_SCOPE}}

### 1.2 Related Documents

| Document | ID / link |
|---|---|
| Project charter | [project-charter.md](../../01-concept/templates/project-charter.md) |
| Non-functional requirements | [non-functional-requirements.md](non-functional-requirements.md) |
| Use case specifications | [use-case-specification.md](use-case-specification.md) |
| Traceability matrix | [requirements-traceability-matrix.md](requirements-traceability-matrix.md) |

### 1.3 Terms and Abbreviations

| Term | Definition |
|---|---|
| Order | A request from a corporate customer to purchase one or more products |

## 2. Business Overview

### 2.1 Business Objectives

| ID | Objective (from charter) | Metric / target |
|---|---|---|
| OBJ-01 | Shorten order processing | Average lead time ≤ 4 hours |

### 2.2 System Context

```mermaid
flowchart LR
    Customer["Corporate customer"] -- "Order, inquiry" --> Sys["{{SYSTEM_NAME}}"]
    Staff["Sales admin staff"] -- "Approval, correction" --> Sys
    Sys -- "Order data" --> ERP["ERP"]
    ERP -- "Stock, price" --> Sys
    Sys -- "Notification" --> Mail["Email service"]
```

### 2.3 To-Be Business Flow

> 📝 **Guidance:** Show the future business flow with swimlanes (one subgraph per actor). Number the steps so that requirements can reference them (e.g. BF-03).

```mermaid
flowchart LR
    subgraph Customer["Customer"]
        C1["BF-01 Enter order"] --> C2["BF-02 Confirm order"]
    end
    subgraph System["System"]
        S1["BF-03 Check stock and credit limit"] --> S2["BF-04 Register order"]
        S2 --> S3["BF-05 Send to ERP"]
    end
    subgraph Staff["Sales admin"]
        T1["BF-06 Approve exception orders"]
    end
    C2 --> S1
    S1 -- "Over credit limit" --> T1
    T1 --> S2
```

## 3. Actors and User Groups

| Actor | Description | Estimated users | Access channel |
|---|---|---|---|
| Corporate customer | Purchasing staff of contracted companies | 3,000 | Web (PC, tablet) |
| Sales admin staff | Internal staff who handle exceptions | 40 | Web (PC, internal network) |

## 4. Functional Requirements

> 📝 **Guidance:** One requirement per row. Use "The system shall ..." phrasing. Each requirement must be necessary, unambiguous, verifiable, and traceable (ISO/IEC/IEEE 29148). Priority uses MoSCoW (Must / Should / Could / Won't this time).

### 4.1 Function List

| ID | Function group | Requirement | Priority | Source | Business flow | Acceptance criterion |
|---|---|---|---|---|---|---|
| FR-001 | Order | The system shall allow a customer to register an order with up to 100 line items. | Must | Workshop 2026-02-10 | BF-01 | An order with 100 items is registered; the 101st item is rejected with a message. |
| FR-002 | Order | The system shall check available stock via ERP before confirming an order. | Must | Sales dept. | BF-03 | Orders exceeding stock show the available quantity and are not confirmed. |
| FR-003 | Approval | The system shall route orders exceeding the customer's credit limit to sales admin for approval. | Must | Credit policy v3 | BF-06 | An over-limit order appears in the approval queue within 1 minute. |

### 4.2 Business Rules

| ID | Rule | Related requirements |
|---|---|---|
| BR-001 | Orders placed after 15:00 are shipped the next business day. | FR-001 |

## 5. Data Requirements

> 📝 **Guidance:** List the main business entities, their key attributes, volumes, and retention. The detailed logical model is created in basic design.

| Entity | Key attributes | Volume (initial / growth) | Retention | Owner |
|---|---|---|---|---|
| Order | Order No., customer, date, status, total | 30,000 / +30,000 per month | 7 years (legal) | Sales |
| Customer | Customer code, name, credit limit | 3,000 / +5% per year | While contracted + 5 years | Sales |

## 6. External Interface Requirements

| ID | Counterpart | Direction | Data | Frequency / timing | Method (tentative) |
|---|---|---|---|---|---|
| IF-001 | ERP | Outbound | Confirmed orders | Near real time (< 5 min) | API or file |
| IF-002 | ERP | Inbound | Stock, prices | On demand | API |

## 7. Screen and Report Requirements

| ID | Screen / report | Main users | Purpose | Priority |
|---|---|---|---|---|
| UI-001 | Order entry | Customer | Enter and confirm orders | Must |
| RP-001 | Daily order summary | Sales admin | Monitor daily volume and exceptions | Should |

## 8. Migration Requirements

| ID | Requirement | Priority |
|---|---|---|
| MG-001 | Open orders in the legacy system shall be migrated before go-live. | Must |

## 9. Constraints and Assumptions

| Type | Description |
|---|---|
| Constraint | Must run on the company-approved cloud platform. |
| Assumption | ERP provides stock inquiry API v2 by {{DATE}}. |

## 10. Open Issues

| ID | Issue | Owner | Due | Status |
|---|---|---|---|---|
| OI-001 | Decide whether partial shipment is allowed | {{NAME}} | YYYY-MM-DD | Open |

## 11. Approval

| Role | Name | Date | Comment |
|---|---|---|---|
| Business owner | | | |
| Project manager | | | |
