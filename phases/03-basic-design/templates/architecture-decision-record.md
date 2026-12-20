# ADR-{{NNN}}: {{DECISION_TITLE}}

[English](architecture-decision-record.md) | [日本語](architecture-decision-record.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-BD-ADR-{{NNN}} |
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

> 📝 **Guidance:** This template follows the lightweight ADR format proposed by Michael Nygard: **Title, Status, Context, Decision, Consequences**. Write one ADR per significant decision — one that is costly to reverse or affects quality attributes, structure, dependencies, interfaces, or construction techniques. Keep it to 1-2 pages. ADRs are immutable once accepted: to change a decision, write a new ADR that supersedes the old one and update the old one's status. Store ADRs as numbered files (e.g. `docs/adr/0001-async-erp-integration.md`) in the project repository.

## 1. Status

> 📝 **Guidance:** One of: Proposed / Accepted / Rejected / Deprecated / Superseded by ADR-xxx. Record the date and decision makers.

| Item | Value |
|---|---|
| Status | Proposed |
| Date | YYYY-MM-DD |
| Deciders | {{ARCHITECT}}, {{TECH_LEAD}}, {{OPS_LEAD}} |
| Related requirements | NFR-PE-01, NFR-RE-02, IF-001 |
| Supersedes / superseded by | - |

## 2. Context

> 📝 **Guidance:** Describe the forces at play: the problem, requirements, constraints, and facts (measured where possible). Write neutrally; do not argue for the decision here.

Example:

- Customers must receive an order confirmation within 2 seconds (NFR-PE-01).
- The ERP API has a measured p95 latency of 1.8 s and a monthly maintenance window of 4 hours, during which it is unavailable.
- Orders must reach ERP within 5 minutes (IF-001).
- The team has operational experience with managed message queues on the company cloud platform.

### 2.1 Options Considered

| Option | Summary | Pros | Cons |
|---|---|---|---|
| A. Synchronous call | API calls ERP during order submission | Simple; immediate consistency | Response time and availability coupled to ERP |
| B. Asynchronous via queue | API stores order and publishes an event; worker sends to ERP | Decoupled; resilient to ERP downtime | Eventual consistency; more components to operate |
| C. Batch file transfer | Orders sent to ERP every 15 minutes | Low integration effort | Violates the 5-minute requirement |

## 3. Decision

> 📝 **Guidance:** State the decision in active voice ("We will ..."). Be specific enough that a developer knows what to do.

We will integrate with ERP **asynchronously via a message queue** (option B). The order API commits the order and an outbox record in one transaction; a relay publishes the event; an integration worker sends it to ERP with idempotent retries (exponential backoff, max 24 hours) and moves failed messages to a dead-letter queue that raises an alert.

```mermaid
sequenceDiagram
    participant C as Customer
    participant API as Order API
    participant DB as Order DB
    participant MQ as Message queue
    participant W as Integration worker
    participant ERP as ERP
    C->>API: Submit order
    API->>DB: Save order and outbox (1 transaction)
    API-->>C: Order confirmed
    DB->>MQ: Relay outbox event
    MQ->>W: Deliver event
    W->>ERP: Send order (idempotency key)
    ERP-->>W: 200 OK
```

## 4. Consequences

> 📝 **Guidance:** List positive, negative, and neutral consequences, including follow-up work and risks. These are inputs to the risk register and detailed design.

| Type | Consequence |
|---|---|
| Positive | Order response time is independent of ERP; orders are accepted during ERP maintenance. |
| Negative | Order status in the portal may lag ERP by up to 5 minutes; users need a "transmitting" status. |
| Negative | Additional components (queue, worker, dead-letter monitoring) must be operated. |
| Follow-up | Define idempotency key and retry policy in the interface specification (IF-001). |
| Follow-up | Add dead-letter queue alert and runbook to operations design. |
| Risk | Message ordering issues for order amendments; mitigated by version number check in ERP adapter. |

## 5. References

- [Interface specification](interface-specification.md)
- [Basic design document](basic-design-document.md)
- Spike report: {{LINK}}
