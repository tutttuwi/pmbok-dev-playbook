# Integration Test Specification

[English](integration-test-specification.md) | [日本語](integration-test-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-ITS-001 |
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

This specification defines the integration test cases for {{SYSTEM_NAME}} according to the integration test plan ({{PROJECT}}-ITP-001).

## 2. Interface Matrix

> 📝 **Guidance:** Derive every row from the detailed design. Each interface must map to at least one test case. Use this table to measure interface coverage.

| IF ID | Caller | Callee | Mechanism | Design reference | Test cases |
|---|---|---|---|---|---|
| IF-INT-001 | Order service | Inventory service | REST `POST /reservations` | DD-001 §4.2 | IT-ORD-001 to IT-ORD-006 |
| IF-INT-002 | Order service | Event bus | Event `OrderPlaced` | DD-001 §4.5 | IT-ORD-010, IT-ORD-011 |
| IF-INT-003 | Settlement batch | Order DB | SQL read `orders` | DD-003 §2.1 | IT-BAT-001 |

## 3. Test Viewpoints

> 📝 **Guidance:** Use these viewpoints to avoid gaps. Not every viewpoint applies to every interface; mark N/A explicitly.

| Viewpoint | What to verify |
|---|---|
| Normal flow | Valid request produces expected response and state change in both components |
| Boundary | Maximum/minimum lengths, quantities, list sizes |
| Data mapping | Field mapping, code values, character encoding, time zones, rounding |
| Error response | Callee errors are translated and propagated as designed |
| Timeout and retry | Caller timeout, retry count, back-off, idempotency key |
| Transaction | Atomicity across components; compensation on partial failure |
| Concurrency | Same resource updated in parallel; optimistic lock conflict |
| Order and duplication | Out-of-order or duplicated events are handled |

## 4. Test Data

| Data set | Description | Preconditions |
|---|---|---|
| DS-IT-01 | Product P-001 stock 10, customer C-001 active | Seed script v1.2 loaded |

## 5. Test Cases

> 📝 **Guidance:** One row per case. Expected results must be observable (response, DB state, log, event). Keep steps short; put long procedures in an appendix.

| Case ID | IF ID | Viewpoint | Preconditions | Steps | Expected result | Priority |
|---|---|---|---|---|---|---|
| IT-ORD-001 | IF-INT-001 | Normal flow | DS-IT-01 | Place order for P-001 qty 2 | 201 returned; reservation row created; stock = 8 | High |
| IT-ORD-002 | IF-INT-001 | Boundary | DS-IT-01 | Place order qty 10 | 201; stock = 0 | High |
| IT-ORD-003 | IF-INT-001 | Error response | DS-IT-01 | Place order qty 11 | 409 `OUT_OF_STOCK` mapped to UI message E-ORD-012; no reservation row | High |
| IT-ORD-004 | IF-INT-001 | Timeout and retry | Inventory delay 5 s injected | Place order qty 1 | Caller times out at 3 s, retries once with same idempotency key; one reservation only | High |
| IT-ORD-005 | IF-INT-001 | Transaction | Order DB write fails after reservation | Place order qty 1 | Compensation releases reservation; stock unchanged | High |
| IT-ORD-006 | IF-INT-001 | Concurrency | Stock 1 | Two parallel orders qty 1 | Exactly one succeeds; other gets 409 | Medium |
| IT-ORD-010 | IF-INT-002 | Normal flow | DS-IT-01 | Place order | `OrderPlaced` published once with schema v2 | High |
| IT-ORD-011 | IF-INT-002 | Order and duplication | Duplicate event replayed | Replay event | Consumer ignores duplicate (idempotent) | Medium |

## 6. Sequence Reference

> 📝 **Guidance:** Add a sequence diagram for complex cases (transactions, compensation) so testers and developers share the same expectation.

```mermaid
sequenceDiagram
    participant UI as "Web UI"
    participant ORD as "Order service"
    participant INV as "Inventory service"
    participant DB as "Order DB"
    UI->>ORD: POST /orders
    ORD->>INV: POST /reservations
    INV-->>ORD: 201 reservationId
    ORD->>DB: INSERT order
    DB-->>ORD: error
    ORD->>INV: DELETE /reservations/{id}
    INV-->>ORD: 204
    ORD-->>UI: 500 E-ORD-099
```

## 7. Execution Record

| Case ID | Build | Executed by | Date | Result | Defect ID | Evidence |
|---|---|---|---|---|---|---|
| IT-ORD-001 | 1.4.0-rc2 | | YYYY-MM-DD | Pass / Fail / Blocked | | link |

## 8. Coverage Summary

| Item | Count |
|---|---|
| Interfaces in matrix | |
| Interfaces with at least one case | |
| Total cases | |
| High priority cases | |
