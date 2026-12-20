# Operations Handover

[English](operations-handover.md) | [日本語](operations-handover.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REL-004 |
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

> 📝 **Guidance:** This document transfers ownership of {{SYSTEM_NAME}} from the project team to the operations organization. Handover is complete only when operations signs section 9. Start filling it in at the beginning of system testing, not at the end of hypercare.

| Item | Value |
|---|---|
| System / service | {{SYSTEM_NAME}} |
| Handover from | Project team ({{PM_NAME}}) |
| Handover to | Operations team ({{OPS_LEAD}}) |
| Planned acceptance date | YYYY-MM-DD |
| Service level reference | [Service level definition](../../13-operations/templates/service-level-definition.md) |
| Operations design reference | [Operations design](../../13-operations/templates/operations-design.md) |

## 2. Handover Process

```mermaid
flowchart LR
    A["Prepare handover items"] --> B["Knowledge transfer sessions"]
    B --> C["Shadowing: project leads, Ops observes"]
    C --> D["Reverse shadowing: Ops leads, project supports"]
    D --> E{"Exit criteria met?"}
    E -- "No" --> B
    E -- "Yes" --> F["Acceptance sign-off"]
    F --> G["Project team released"]
```

## 3. Documents

| # | Document | Location | Version | Owner after handover | Accepted |
|---|---|---|---|---|---|
| 1 | System overview and architecture | {{LINK}} | 1.0 | Ops lead | Yes / No |
| 2 | Operations design (monitoring, backup, jobs) | {{LINK}} | | | |
| 3 | Operations procedures / runbooks (start, stop, recovery) | {{LINK}} | | | |
| 4 | Job schedule and dependency chart | {{LINK}} | | | |
| 5 | Interface list and partner contacts | {{LINK}} | | | |
| 6 | Configuration and parameter list | {{LINK}} | | | |
| 7 | Known issues and workarounds | {{LINK}} | | | |
| 8 | User manual and FAQ for help desk | {{LINK}} | | | |
| 9 | Disaster recovery procedure | {{LINK}} | | | |
| 10 | Source code, build and deploy procedure | {{LINK}} | | | |

## 4. Accounts, Access, and Secrets

> 📝 **Guidance:** List accounts, not passwords. Secrets are transferred through the secret management tool; personal accounts of project members are disabled at handover.

| Account / role | System | Purpose | Current holder | New holder | Transfer method | Done |
|---|---|---|---|---|---|---|
| Cloud admin role | {{CLOUD}} | Infrastructure changes | Project lead | Ops group | Group membership change | |
| DB admin | Production DB | Maintenance | DBA (project) | DBA (ops) | Vault path rotation | |
| Monitoring tool admin | {{TOOL}} | Alert rules | Tech Lead | Ops group | | |
| Certificate and domain registrar | | Renewal | | | | |

## 5. Monitoring and Alerts

| Item | Status | Notes |
|---|---|---|
| Dashboards reviewed with Ops | Done / Open | |
| Alert rules and thresholds agreed | | |
| Alert routing to Ops on-call | | |
| Synthetic checks / external monitoring | | |
| Log retention and search access | | |
| SLO dashboard and error budget policy | | |

## 6. Knowledge Transfer Sessions

| # | Topic | Presenter | Attendees | Date | Materials | Completed |
|---|---|---|---|---|---|---|
| KT-01 | Architecture and data flow | Architect | Ops team | YYYY-MM-DD | Slides, diagram | |
| KT-02 | Daily operations and job schedule | Tech Lead | Ops operators | | Runbooks | |
| KT-03 | Incident handling and common failures | Developers | Ops on-call | | Known issues list | |
| KT-04 | Deployment and rollback | Tech Lead | Ops engineers | | Release runbook | |
| KT-05 | Security operations (patching, access review) | Security | Ops | | | |
| KT-06 | Disaster recovery drill | Tech Lead | Ops | | DR procedure | |

## 7. Open Items Transferred to Operations

| ID | Item | Type | Priority | Owner after handover | Due |
|---|---|---|---|---|---|
| D-0471 | CSV export timeout | Known defect | Medium | Application maintenance team | v{{X.Y.Z+1}} |

## 8. Exit Criteria for Handover

| # | Criterion | Met |
|---|---|---|
| 1 | All documents in section 3 accepted | |
| 2 | Accounts transferred; project personal access removed | |
| 3 | Ops on-call handled at least {{N}} alerts / incidents independently | |
| 4 | No open Severity 1/2 incident caused by the release | |
| 5 | All KT sessions completed and attendance recorded | |
| 6 | Support contract / maintenance contract in effect | |

## 9. Acceptance Sign-off

| Role | Name | Decision | Date | Signature |
|---|---|---|---|---|
| Ops lead | | Accepted / Accepted with conditions / Not accepted | | |
| Service owner | | | | |
| PM | | | | |

Conditions (if any):

## 10. Project Closing Links

- Lessons learned: [lessons-learned](../../../management/templates/lessons-learned.md)
- Project closure report: [project-closure-report](../../../management/templates/project-closure-report.md)
