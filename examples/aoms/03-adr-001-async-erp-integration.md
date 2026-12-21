# ADR-001: Asynchronous Order Integration with ERP via Message Queue

[English](03-adr-001-async-erp-integration.md) | [日本語](03-adr-001-async-erp-integration.ja.md)

> Filled-in example for the fictional AOMS project. Template: [architecture-decision-record.md](../../phases/03-basic-design/templates/architecture-decision-record.md).

| Item | Value |
|---|---|
| Document ID | AOMS-BD-ADR-001 |
| Version | 1.0 |
| Status | Approved |
| Author | Watanabe (Architect) |
| Reviewers | Yamamoto (Ops lead), Nakamura (Security lead), ERP team lead, Mirai Systems tech lead |
| Approver | Watanabe (Architect), Takahashi (PM) for schedule impact |
| Last updated | 2027-05-14 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-05-07 | Watanabe | Initial draft after ERP spec delay was confirmed (R-01) |
| 1.0 | 2027-05-14 | Watanabe | Accepted at architecture review AR-04 |

## 1. Status

| Item | Value |
|---|---|
| Status | Accepted |
| Date | 2027-05-14 |
| Deciders | Watanabe (Architect), Mirai Systems tech lead, Yamamoto (Ops lead) |
| Related requirements | IF-001, NFR-PE-02, NFR-RE-02, NFR-RE-03, NFR-CO-01 |
| Supersedes / superseded by | - |

## 2. Context

- The order submit API must respond within p95 1.0 s at the morning peak of 300 orders per hour (NFR-PE-02).
- The ERP order registration API in the ERP test system has a measured p95 of 1.6 s. ERP is unavailable during its nightly batch (00:30–05:30) and a monthly Sunday maintenance window.
- Orders must reach ERP within 5 minutes during service hours (IF-001).
- Risk R-01 has materialized: the ERP team moved the order interface specification from 2027-04-30 to an expected 2027-07-16. Only draft message schema v0.8 is available. Waiting would delay build by about 8 weeks.
- The company cloud platform offers a managed message queue; IT Operations already runs it for two other systems.

### 2.1 Options Considered

| Option | Summary | Pros | Cons |
|---|---|---|---|
| A. Synchronous call | Order API calls the ERP API during order submission | Simple; customer sees the ERP order number at once | p95 1.6 s alone breaks NFR-PE-02; AOMS unusable when ERP is down; build blocked until the spec is final |
| B. Asynchronous via queue | Order API stores the order and an outbox record; a worker sends it to ERP | Meets NFR-PE-02; orders accepted when ERP is down; build can start against a mock of schema v0.8 | Eventual consistency; queue, worker, and dead-letter monitoring to operate |
| C. Batch file transfer | Orders sent to ERP as a file every 15 minutes | Low integration effort | Breaks the 5-minute requirement; errors found late |

## 3. Decision

We will integrate orders with ERP **asynchronously via the managed message queue** (option B).

- The order API saves the order and an outbox record in one database transaction and returns the AOMS order number with status "Transmitting".
- A relay publishes outbox records to the queue. The ERP integration worker sends each message to ERP with retries (exponential backoff, up to 2 hours, then dead-letter queue with alert).
- Each message carries the order number and revision number; ERP discards duplicates and older revisions.
- The ERP adapter hides the message schema. Until the final spec arrives, development and integration tests use an ERP mock built from schema v0.8 and contract tests that will run against the real ERP test system.

```mermaid
sequenceDiagram
    participant C as Customer
    participant API as Order API
    participant DB as Order DB
    participant MQ as Message queue
    participant W as ERP worker
    participant ERP as ERP
    C->>API: POST /orders
    API->>DB: Save order and outbox (1 transaction)
    API-->>C: 201 Created, status Transmitting
    DB->>MQ: Relay outbox event
    MQ->>W: Deliver event
    W->>ERP: Register order (order no. and revision)
    ERP-->>W: Accepted, ERP order no.
    W->>DB: Status Accepted
```

## 4. Consequences

| Type | Consequence |
|---|---|
| Positive | Order response time and availability no longer depend on ERP; orders are accepted during ERP maintenance and queued. |
| Positive | Build starts on schedule against the ERP mock; R-01 impact limited to contract test rework (estimated 2 person-weeks). |
| Negative | The customer sees "Transmitting" for up to 5 minutes; UI and help text must explain it. |
| Negative | Additional components to operate: queue, worker, dead-letter queue, outbox relay. |
| Follow-up | Define message schema, revision rules, and retry policy in the interface specification (IF-001) when ERP spec v1.0 arrives. |
| Follow-up | Add queue depth, consumer lag, and dead-letter alerts and a runbook to operations design (NFR-OP-01). |
| Risk | A stalled consumer would delay orders without errors on the customer side; mitigated by a consumer lag alert (> 5 min) and a restart runbook. |
| Risk | Mock and real ERP may differ; mitigated by contract tests in external integration test (phase 08). |

## 5. References

- [Basic design document AOMS-BD-001](03-basic-design-document.md)
- [Requirements definition AOMS-REQ-001](02-requirements-definition.md) (IF-001)
- Spike report SP-03 "ERP latency and queue throughput" (2027-05-10)
