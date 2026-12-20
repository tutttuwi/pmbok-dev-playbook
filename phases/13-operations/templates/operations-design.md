# Operations Design

[English](operations-design.md) | [日本語](operations-design.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-OPS-001 |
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

> 📝 **Guidance:** Start this document during basic design, when the architecture is known, and finalize it before the Go/No-Go meeting. Each section should trace to a non-functional requirement (e.g. NFR-AVL-01). If a requirement is not covered here, operations will discover it during an outage.

| Item | Value |
|---|---|
| System | {{SYSTEM_NAME}} |
| Service hours | e.g. 24/7; online 6:00-24:00, batch 0:00-6:00 |
| Support hours | e.g. Help desk weekdays 9:00-18:00; on-call 24/7 for Sev 1/2 |
| Related documents | Non-functional requirements, basic design, service level definition |

## 2. Operations Organization

```mermaid
flowchart TD
    U["Users"] --> SD["Service desk (L1)"]
    MON["Monitoring / alerts"] --> OPS["Operations team (L1.5 / on-call)"]
    SD --> OPS
    OPS --> APP["Application maintenance (L2)"]
    OPS --> INF["Infrastructure team (L2)"]
    APP --> VEN["Vendor / product support (L3)"]
    INF --> VEN
```

| Team | Responsibility | Hours | Contact |
|---|---|---|---|
| Service desk | User contact, ticket logging, service requests | Weekdays 9-18 | |
| Operations team | Monitoring, job operations, first response | 24/7 | |
| Application maintenance | Diagnosis and fixes of application issues | Weekdays + on-call | |

## 3. Monitoring Design

| ID | Target | Type | Metric / condition | Threshold | Interval | Alert level | Notified to |
|---|---|---|---|---|---|---|---|
| MON-01 | Web front | Synthetic (external) | HTTP status of `/health` | Non-200 for 3 consecutive checks | 1 min | Critical | On-call |
| MON-02 | API | SLI | Error rate (5xx) | > 1% over 5 min | 1 min | Critical | On-call |
| MON-03 | API | SLI | p95 latency | > 800 ms over 10 min | 1 min | Warning | Ops channel |
| MON-04 | DB | Resource | Storage used | > 80% / > 90% | 5 min | Warning / Critical | Ops / On-call |
| MON-05 | Batch | Job | `JOB-ORD-210` not finished | Not completed by 05:30 | Event | Critical | On-call |
| MON-06 | Logs | Security | Repeated login failures | > 50 per IP in 5 min | 1 min | Warning | Security |

> 📝 **Guidance:** Monitor symptoms that users feel (SLIs) first, then causes (resources). Every alert must have an owner and a linked procedure; an alert without an action should be a dashboard item, not an alert.

## 4. Alert Levels and Escalation

| Level | Meaning | Notification | Response | Escalation |
|---|---|---|---|---|
| Critical | User impact now or imminent; SLO at risk | Page on-call (phone / push) | Acknowledge within 15 min | To L2 after 30 min without progress; incident manager informed |
| Warning | Degradation or trend toward failure | Ops channel and ticket | Investigate within business hours | To L2 if not resolved in 1 business day |
| Info | State change for awareness | Dashboard / log only | None | — |

## 5. Backup and Restore

| Target | Method | Frequency | Retention | Storage location | RPO | Restore time (tested) | Last restore test |
|---|---|---|---|---|---|---|---|
| Production DB | Full + point-in-time logs | Daily full, continuous logs | 35 days | Separate region | 5 min | 1 h 20 min | YYYY-MM-DD |
| File storage | Snapshot | Daily | 30 days | Separate account | 24 h | 40 min | |
| Configuration | Version control | On change | Indefinite | Repository | 0 | — | — |

> 📝 **Guidance:** Schedule restore tests at least every six months and record the actual time. Protect backups from deletion by the same credentials that run production (separate account or immutable storage).

## 6. Job Operations

| Job ID | Description | Schedule | Predecessor | Max duration | On failure | Rerunnable |
|---|---|---|---|---|---|---|
| JOB-ORD-200 | Daily order extract | Daily 00:30 | Online close | 30 min | Alert Critical; rerun after fix | Yes |
| JOB-ORD-210 | Order cancellation settlement | Daily 01:00 | JOB-ORD-200 | 60 min | Alert Critical; contact app maintenance | Yes (idempotent) |

```mermaid
flowchart LR
    A["Online close 00:00"] --> B["JOB-ORD-200"]
    B --> C["JOB-ORD-210"]
    C --> D["JOB-RPT-300 reports"]
    D --> E["Online open 06:00"]
```

## 7. Capacity Management

| Resource | Current usage | Growth assumption | Threshold for action | Review cycle | Action |
|---|---|---|---|---|---|
| DB storage | 120 GB | +8 GB / month | 70% of allocated | Monthly | Expand volume; archive data older than 3 years |
| API instances | Peak 55% CPU | +20% users / year | Peak > 70% | Monthly | Adjust autoscaling limits |
| External API quota | 40% of limit | Linked to orders | 70% | Monthly | Negotiate higher quota |

## 8. Access Management

| Item | Rule |
|---|---|
| Privileged access | Requested per task, approved by Ops lead, time-limited, session recorded |
| Account provisioning | Through service request with manager approval |
| Periodic review | Quarterly review of all accounts and roles; remove leavers within 1 business day |
| Shared / service accounts | Owner assigned; secrets in secret manager; rotated every {{N}} days |
| Audit logs | Retained {{N}} months; protected from modification |

## 9. Change and Release Operations

| Change type | Examples | Approval | Lead time |
|---|---|---|---|
| Standard (pre-approved) | Certificate renewal, scaling within limits | Pre-approved procedure | None |
| Normal | Application release, schema change | Change authority / CAB | 5 business days |
| Emergency | Fix for Sev 1/2 incident | Emergency change authority | Immediate; reviewed afterwards |

## 10. Operational Calendar

| Period | Event | Operations impact |
|---|---|---|
| Daily 00:00-06:00 | Batch window | Online services restricted |
| Monthly, 1st business day | Month-end closing | Change freeze; extra monitoring |
| Quarterly | Access review, restore test | Ops workload |
| Yearly, {{MONTH}} | Peak season / fiscal year end | Change freeze; capacity check beforehand |
| Yearly | DR drill | Planned failover test |

## 11. Disaster Recovery

| Item | Value |
|---|---|
| RTO / RPO | e.g. 4 h / 15 min |
| DR site / region | |
| Decision maker for failover | |
| Procedure | {{LINK}} |
| Drill frequency | Yearly |

## 12. Open Items

| ID | Item | Owner | Due |
|---|---|---|---|
| | | | |
