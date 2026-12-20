# Service Level Definition

[English](service-level-definition.md) | [日本語](service-level-definition.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-OPS-002 |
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

## 1. Purpose and Scope

> 📝 **Guidance:** This document defines what "good service" means for {{SYSTEM_NAME}}, how it is measured, and what happens when it is not met. Keep three levels separate:
>
> - **SLA**: commitment to customers or business units, possibly with penalties or service credits.
> - **SLO**: internal target, stricter than the SLA, used by the team to steer work.
> - **SLI**: the measured indicator behind each SLO.

| Item | Value |
|---|---|
| Service | {{SYSTEM_NAME}} |
| Service owner | |
| Customers / business units | |
| Effective from | YYYY-MM-DD |
| Review cycle | Every 6 months, or after a major change |

## 2. Service Hours

| Item | Value |
|---|---|
| Service hours | e.g. 24/7 except planned maintenance |
| Planned maintenance window | e.g. Sunday 02:00-05:00, announced 5 business days ahead |
| Support hours | e.g. Service desk weekdays 9:00-18:00; Sev 1/2 24/7 |

## 3. Service Level Table

| ID | Item | SLI (definition) | SLO (internal) | SLA (committed) | Window | Measurement source |
|---|---|---|---|---|---|---|
| SL-01 | Availability | Successful requests / valid requests at the load balancer (5xx = bad) | 99.9% | 99.5% | 28-day rolling (SLO) / calendar month (SLA) | Load balancer logs |
| SL-02 | Latency | Requests completed < 500 ms / all successful requests | 95% | 90% | 28-day rolling | APM |
| SL-03 | Batch completion | Days `JOB-RPT-300` finished by 06:00 / days in period | 99% | 97% | Calendar month | Job scheduler |
| SL-04 | Data durability | RPO achieved in restore tests | 15 min | 1 h | Per test | Restore test record |
| SL-05 | Incident response | Sev 1 acknowledged within 15 min / all Sev 1 | 100% | 95% | Calendar month | Incident tool |
| SL-06 | Service request | Standard requests fulfilled within 2 business days | 95% | 90% | Calendar month | Ticket tool |

## 4. Measurement Method

> 📝 **Guidance:** Define exactly what counts as a valid event and what is excluded. Ambiguity here leads to monthly disputes.

| Item | Rule |
|---|---|
| Valid events | Requests from real users and partner systems; synthetic checks counted separately |
| Exclusions | Planned maintenance announced in time; client errors (4xx) except 429; outages caused by the customer |
| Data retention | Raw measurement data kept 13 months |
| Calculation | Automated; dashboard updated every 5 min; monthly figure frozen on 3rd business day |
| Disputes | Raised within 10 business days of report; resolved in service review |

## 5. Error Budget Policy

| Budget remaining (28 days) | State | Actions |
|---|---|---|
| > 50% | Healthy | Normal release cadence |
| 25-50% | Caution | Review risky changes; prioritize reliability items in next sprint |
| 0-25% | At risk | Only low-risk changes; reliability work first; inform service owner |
| Exhausted | Freeze | Feature releases stop except fixes; postmortem required; resume when budget recovers or service owner approves exception |

```mermaid
stateDiagram-v2
    [*] --> Healthy
    Healthy --> Caution: budget below 50%
    Caution --> AtRisk: budget below 25%
    AtRisk --> Freeze: budget exhausted
    Freeze --> Caution: budget recovered
    Caution --> Healthy: budget above 50%
    AtRisk --> Caution: budget above 25%
```

## 6. Incident Severity and Response Targets

| Severity | Definition | Response | Status update | Target restore |
|---|---|---|---|---|
| Sev 1 | Service down or data loss for many users | 15 min | Every 30 min | 4 h |
| Sev 2 | Major function down; no workaround | 30 min | Every 1 h | 8 h |
| Sev 3 | Partial impact; workaround exists | 4 business hours | Daily | 5 business days |
| Sev 4 | Minor or cosmetic | 2 business days | On change | Next release |

## 7. Reporting

| Report | Audience | Frequency | Content | Owner |
|---|---|---|---|---|
| SLO dashboard | Team, service owner | Real time | SLI, error budget | Ops |
| Monthly operations report | Service owner, business owner | Monthly | SLA/SLO results, incidents, changes, capacity, improvements | Ops lead |
| Service review meeting | Service owner, customers | Monthly / quarterly | Report review, decisions, improvement plan | Service owner |

## 8. Consequences of Breach

| Item | Rule |
|---|---|
| SLO breach | Postmortem or improvement item; error budget policy applies |
| SLA breach | Formal report within 5 business days; service credit as per contract (if any) |
| Repeated breach (3 months) | Improvement plan approved by service owner and sponsor |

## 9. Responsibilities of the Customer

- Report incidents through the agreed channel with required information.
- Approve planned maintenance windows and notify business peaks in advance.
- Name contacts for escalation and service reviews.

## 10. Approval

| Role | Name | Date | Signature |
|---|---|---|---|
| Service owner | | | |
| Business owner (customer) | | | |
| Ops lead | | | |
