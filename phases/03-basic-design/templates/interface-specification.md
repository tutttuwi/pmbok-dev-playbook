# Interface Specification: {{INTERFACE_NAME}}

[English](interface-specification.md) | [日本語](interface-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-BD-003 |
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

> 📝 **Guidance:** This document is the agreement between this system and an external system (or another subsystem). Both sides must approve it. It is the basis for the external integration test. For REST APIs, keep a machine-readable definition (e.g. OpenAPI) in the repository and reference it; this document covers the agreement items that a schema cannot express (timing, volumes, error handling, operations).

## 2. Interface List

| IF ID | Name | Counterpart | Direction | Method | Timing | Related requirements |
|---|---|---|---|---|---|---|
| IF-001 | Order transmission | ERP | Outbound | REST (async via worker) | Within 5 min of confirmation | FR-002, ADR-001 |
| IF-002 | Stock inquiry | ERP | Outbound request / inbound response | REST (sync) | On demand | FR-002 |
| IF-003 | Product master | ERP | Inbound | File (CSV over SFTP) | Daily 00:30 | FR-005 |

```mermaid
flowchart LR
    Sys["{{SYSTEM_NAME}}"] -- "IF-001 Order (REST)" --> ERP["ERP"]
    Sys -- "IF-002 Stock inquiry (REST)" --> ERP
    ERP -- "IF-003 Product master (CSV/SFTP)" --> Sys
```

## 3. Interface Details

> 📝 **Guidance:** Copy this section for each interface.

### 3.1 IF-001 Order Transmission

#### 3.1.1 Overview

| Item | Value |
|---|---|
| Counterpart owner | {{ERP_TEAM}}, contact: {{NAME}} |
| Protocol | HTTPS (TLS 1.2+), REST, JSON (UTF-8) |
| Endpoint | `POST /erp/v2/orders` (per environment: see section 5) |
| Authentication | OAuth 2.0 client credentials; token lifetime 1 hour |
| Synchronous / asynchronous | Asynchronous from the user's view; synchronous HTTP call from the worker |
| Volume | Average 1,500/day; peak 200/hour; max payload 200 KB |
| Idempotency | Header `Idempotency-Key` = order number + version |

#### 3.1.2 Sequence

```mermaid
sequenceDiagram
    participant W as Integration worker
    participant Auth as ERP auth server
    participant ERP as ERP order API
    W->>Auth: Request token (client credentials)
    Auth-->>W: Access token
    W->>ERP: POST /orders (Idempotency-Key)
    alt Accepted
        ERP-->>W: 201 Created (ERP order no.)
    else Duplicate
        ERP-->>W: 409 Conflict (existing ERP order no.)
    else Validation error
        ERP-->>W: 400 Bad Request (error code)
    else ERP unavailable
        ERP-->>W: 503 / timeout
    end
```

#### 3.1.3 Data Items (Request)

| No | Item | JSON path | Type | Length / format | Required | Description | Mapping source |
|---|---|---|---|---|---|---|---|
| 1 | Order number | `$.orderNo` | string | 12, `ORD` + 9 digits | Yes | Unique per order | ORDER.order_no |
| 2 | Customer code | `$.customerCode` | string | 8 | Yes | ERP customer code | CUSTOMER.erp_code |
| 3 | Order date | `$.orderedAt` | string | ISO 8601 with offset | Yes | | ORDER.ordered_at |
| 4 | Lines | `$.lines[]` | array | 1-100 items | Yes | | ORDER_LINE |
| 5 | Product code | `$.lines[].productCode` | string | 10 | Yes | | ORDER_LINE.product_code |
| 6 | Quantity | `$.lines[].quantity` | integer | 1-9999 | Yes | | ORDER_LINE.quantity |

#### 3.1.4 Data Items (Response)

| No | Item | JSON path | Type | Description |
|---|---|---|---|---|
| 1 | ERP order number | `$.erpOrderNo` | string | Stored in ORDER.erp_order_no |
| 2 | Error code | `$.error.code` | string | Present only on 4xx |

#### 3.1.5 Error Handling and Retry

| Case | Detection | Action by this system | Action by counterpart |
|---|---|---|---|
| 409 duplicate | Status code | Treat as success; store returned ERP order no. | - |
| 400 validation | Status code | No retry; move to dead-letter queue; alert Ops; business correction | Provide error code list |
| 5xx / timeout (10 s) | Status / timer | Retry with exponential backoff (1, 2, 4 ... max 30 min) up to 24 hours | Restore service per SLA |
| Token expired | 401 | Refresh token and retry once | - |

### 3.2 IF-003 Product Master (File)

| Item | Value |
|---|---|
| File name | `PRODUCT_YYYYMMDD.csv` + `.end` trigger file |
| Encoding / line ending | UTF-8 (no BOM) / LF |
| Header row | Yes |
| Record layout | Product code (10), name (100), unit price (decimal 10,2), status (1) |
| Transfer | ERP pushes via SFTP to `/inbound/product/` by 00:30 |
| Completeness check | Record count in trailer row matches; missing file by 01:00 raises alert |
| Reprocessing | Same file may be resent; load is full replace and idempotent |

## 4. Non-Functional Agreements

| Item | Agreement |
|---|---|
| Counterpart availability | ERP API 99.5% monthly; maintenance first Sunday 00:00-04:00 |
| Response time | IF-002 p95 ≤ 1.5 s |
| Rate limit | 20 requests/s per client |
| Change notification | Breaking changes announced ≥ 3 months in advance; versioned endpoints |

## 5. Environments and Connection

| Environment | Endpoint / host | Test data owner | Available from |
|---|---|---|---|
| Integration test | {{URL}} | ERP team | YYYY-MM-DD |
| Staging | {{URL}} | ERP team | YYYY-MM-DD |
| Production | {{URL}} | - | YYYY-MM-DD |

## 6. Test Agreement

| Item | Agreement |
|---|---|
| External integration test period | YYYY-MM-DD to YYYY-MM-DD |
| Test cases provided by | This system (scenarios); ERP team (error simulation) |
| Contact during tests | {{NAME}}, {{CHANNEL}} |

## 7. Approval

| Role | Organization | Name | Date |
|---|---|---|---|
| Interface owner (this system) | | | |
| Interface owner (counterpart) | | | |
