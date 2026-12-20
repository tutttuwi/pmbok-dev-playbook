# Interface Test Specification

[English](interface-test-specification.md) | [日本語](interface-test-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-IFTS-001 |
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

## 1. Target Interface

> 📝 **Guidance:** Create one specification per counterpart, or one section per interface. Reference the exact version of the interface specification agreed with the counterpart.

| Item | Value |
|---|---|
| IF ID | IF-EXT-001 |
| Counterpart | Payment provider {{PSP}} |
| Interface specification | {{PROJECT}}-IF-001 v1.3 (counterpart doc: API Reference 2026-01) |
| Protocol | HTTPS REST, JSON, mutual TLS |
| Timeout / retry design | Connect 2 s, read 5 s; retry 2 times, exponential back-off 1 s / 2 s; idempotency key header |

## 2. Message Conformance Checks

> 📝 **Guidance:** Validate every message type against the agreed specification. Automate schema validation where possible (OpenAPI, XSD, layout definitions).

| Check ID | Message | Item | Rule | Method |
|---|---|---|---|---|
| CF-001 | Payment request | Schema | Conforms to OpenAPI `PaymentRequest` | Automated schema validation |
| CF-002 | Payment request | `amount` | Integer, minor units, 1 to 9,999,999 | Boundary cases |
| CF-003 | Payment request | `customer_name` | UTF-8, max 40 chars, no control characters | Boundary + multibyte |
| CF-004 | Daily file (IF-EXT-002) | Record layout | Fixed 256 bytes, Shift_JIS, CRLF, trailer record count = body count | Layout checker |
| CF-005 | All | Date/time | ISO 8601 with offset `+09:00` | Field inspection |

## 3. Test Cases

| Case ID | Category | Precondition / data | Action | Expected result | Counterpart action needed |
|---|---|---|---|---|---|
| EIT-001-01 | Connectivity | Client cert installed | TLS handshake and auth call | 200 on `/health`; certificate chain valid | None |
| EIT-001-02 | Normal flow | Test card ...0001 | Authorize ¥1,000 | 201, `status=authorized`; our order status `PAID` | None |
| EIT-001-03 | Error response | Test card ...0002 | Authorize ¥1,000 | 402 `card_declined`; user message E-PAY-003; no retry | Use decline test card |
| EIT-001-04 | Error response | Invalid API key | Authorize | 401; alert raised; no retry | None |
| EIT-001-05 | Timeout | Counterpart delay 10 s | Authorize | Read timeout 5 s; status `PENDING`; reconciliation job resolves later | Provider delay simulation |
| EIT-001-06 | Retry | 503 returned once | Authorize | One retry after 1 s with same idempotency key; single charge | Provider error simulation |
| EIT-001-07 | Idempotency | Same request sent twice | Authorize twice with same key | Second call returns the original result; single charge | None |
| EIT-001-08 | Rate limit | Burst 15 req/s | Authorize | 429 handled with back-off; no lost orders | None |
| EIT-001-09 | Outage | Provider maintenance window | Authorize | Circuit opens; user message E-PAY-009; queued for retry | Maintenance schedule shared |
| EIT-002-01 | File transfer | Daily file 200k records | Receive and load | All records loaded; control totals match trailer | Send test file |
| EIT-002-02 | File transfer | Truncated file | Receive | File rejected; no partial load; alert raised | Send truncated file |

## 4. Sequence Diagrams

> 📝 **Guidance:** Draw the agreed behavior for normal flow and the main abnormal flows. Use the same diagrams in joint meetings with the counterpart.

### 4.1 Normal Flow with Idempotency

```mermaid
sequenceDiagram
    participant SYS as "Our system"
    participant PSP as "Payment provider"
    SYS->>PSP: POST /payments (Idempotency-Key: K1)
    PSP-->>SYS: 201 authorized
    Note over SYS: Order status = PAID
    SYS->>PSP: POST /payments (Idempotency-Key: K1) resend
    PSP-->>SYS: 201 authorized (same payment id)
    Note over SYS,PSP: Single charge only
```

### 4.2 Timeout, Retry, and Reconciliation

```mermaid
sequenceDiagram
    participant SYS as "Our system"
    participant PSP as "Payment provider"
    participant JOB as "Reconciliation job"
    SYS->>PSP: POST /payments (Key: K2)
    Note over SYS: No response in 5 s
    SYS->>PSP: Retry after 1 s (Key: K2)
    Note over SYS: No response in 5 s
    SYS->>SYS: Mark order PENDING
    JOB->>PSP: GET /payments?key=K2
    PSP-->>JOB: 200 authorized
    JOB->>SYS: Update order to PAID
```

## 5. Execution Record

| Case ID | Date / slot | Build | Executed by (ours / counterpart) | Result | Defect ID | Owner side | Evidence |
|---|---|---|---|---|---|---|---|
| EIT-001-02 | YYYY-MM-DD / S-03 | 1.5.0 | / | Pass / Fail / Blocked | | Ours / Counterpart / Spec | Request/response log |

## 6. Evidence Rules

- Keep request and response logs with timestamps for every case; mask card numbers and personal data.
- For file interfaces, keep file name, size, hash, and record counts.
- Store evidence in {{EVIDENCE_LOCATION}} with case ID as the folder name.
