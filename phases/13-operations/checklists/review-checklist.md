# Operations Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the operations design and service level definition (draft before system test, final before Go/No-Go), incident postmortems, and monthly operations reports.

- Priority: `Must` = blocking; `Should` = fix or justify.
- Result: `OK`, `NG`, or `N/A` (state the reason in Notes).

## 1. Completeness and Traceability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-01 | Every operability, availability, and recovery requirement (NFR) is traced to a section of the operations design. | Must | | |
| OPS-02 | Service hours, support hours, and planned maintenance windows are defined and agreed with the business owner. | Must | | |
| OPS-03 | The operations organization (L1/L2/L3), contacts, and escalation paths are defined, including vendors. | Must | | |
| OPS-04 | Operations procedures exist for start, stop, failover, recovery, and every alert that requires action. | Must | | |

## 2. Monitoring and Alerting

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-05 | User-facing symptoms (SLIs: availability, latency, errors) are monitored, not only resource metrics. | Must | | |
| OPS-06 | Each alert has a threshold, alert level, notification target, and linked procedure. | Must | | |
| OPS-07 | Alerts that require no action are removed or turned into dashboard items to prevent alert fatigue. | Should | | |
| OPS-08 | External (synthetic) monitoring detects outages that internal monitoring cannot see. | Should | | |
| OPS-09 | Batch jobs are monitored for failure and for late completion against their deadline. | Must | | |
| OPS-10 | Log retention, search access, and protection of audit logs are defined. | Must | | |

## 3. Service Levels (SLA / SLO / SLI)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-11 | Each SLO has a precise SLI definition (good events / valid events), window, and data source. | Must | | |
| OPS-12 | SLOs are stricter than SLAs, and both are consistent with the non-functional requirements. | Must | | |
| OPS-13 | Exclusions (planned maintenance, client errors, customer-caused outages) are explicitly defined. | Must | | |
| OPS-14 | An error budget policy is agreed with the business owner, including what happens when the budget is exhausted. | Should | | |
| OPS-15 | Incident severity definitions and response targets are identical in the SLA, operations design, and incident tool. | Must | | |

## 4. Backup, Recovery, and Continuity

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-16 | Backup targets, frequency, retention, and location meet the RPO. | Must | | |
| OPS-17 | Restore has been tested, and the measured restore time meets the RTO. | Must | | |
| OPS-18 | Backups are protected from deletion or encryption by compromised production credentials. | Must | | |
| OPS-19 | Disaster recovery procedure, failover decision maker, and drill schedule are defined. | Should | | |

## 5. Job, Capacity, and Change Operations

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-20 | Job schedule, dependencies, maximum duration, and rerun procedures are defined for every job. | Must | | |
| OPS-21 | Capacity thresholds, growth assumptions, and review cycle are defined for key resources and external quotas. | Should | | |
| OPS-22 | Change types (standard, normal, emergency), approvers, and lead times are defined. | Must | | |
| OPS-23 | The operational calendar includes month-end, peak seasons, change freezes, and periodic tasks. | Should | | |

## 6. Security Operations and Access

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-24 | Privileged access is requested per task, approved, time-limited, and recorded. | Must | | |
| OPS-25 | Periodic access reviews and timely removal of leavers are defined. | Must | | |
| OPS-26 | Patch management policy defines deadlines by severity (e.g. Critical within 7 days). | Must | | |
| OPS-27 | Secrets and service accounts have owners, are stored in a secret manager, and are rotated. | Must | | |

## 7. Incident Postmortem

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-28 | The postmortem is blameless: roles instead of names; no judgement of individuals. | Must | | |
| OPS-29 | Impact is quantified (users, business, SLO / error budget, SLA). | Must | | |
| OPS-30 | The timeline covers trigger, detection, decisions, communications, and recovery in a single time zone. | Must | | |
| OPS-31 | Root cause analysis (e.g. five whys) reaches causes the organization can change. | Must | | |
| OPS-32 | Each action item is specific, classified (prevent / detect / mitigate), with one owner and a due date. | Must | | |
| OPS-33 | Lessons learned are shared beyond the team and, where relevant, risks are added to the risk register. | Should | | |

## 8. Operations Report and Continual Improvement

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| OPS-34 | The report states overall status and decisions requested at the top. | Should | | |
| OPS-35 | SLA/SLO results are shown with trends against previous months. | Must | | |
| OPS-36 | KPIs (incidents, MTTA/MTTR, change success, request fulfilment, toil) are reported with targets. | Should | | |
| OPS-37 | Postmortem action completion is tracked, and overdue items are escalated. | Must | | |
| OPS-38 | Benefits defined in the business case are measured and reported. | Should | | |
| OPS-39 | Improvements are recorded in a prioritized backlog and implemented through change enablement. | Should | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers | |
| Scope (documents and versions) | |
| Defects found | Critical: 0 / Major: 0 / Minor: 0 |
| Decision | Approved / Approved with conditions / Re-review required |
| Conditions / follow-up | |
