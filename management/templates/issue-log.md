# Issue Log

[English](issue-log.md) | [日本語](issue-log.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-ISS-001 |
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

> 📝 **Guidance:** An issue is a current problem, gap, or open question that blocks or threatens progress and needs a decision or action. Use this log for project-level issues. Product defects found in reviews and tests go to the defect tracker (see the [Defect management guideline](defect-management-guideline.md)); uncertain future events go to the [Risk register](risk-register.md); requests to change a baseline go to a [Change request](change-request.md).

| Situation | Where to record |
|---|---|
| "The test environment is not available yet and testing cannot start" | Issue log |
| "The test environment might be late next month" | Risk register |
| "The login screen shows the wrong error message" | Defect tracker |
| "The business wants to add a CSV export" | Change request |

## 2. Priority Definitions

| Priority | Definition | Target resolution |
|---|---|---|
| P1 Critical | Blocks a critical-path activity or a gate | 2 working days; daily follow-up |
| P2 High | Blocks non-critical work or a team | 5 working days |
| P3 Medium | Causes inefficiency; workaround exists | 10 working days |
| P4 Low | Minor; can be resolved opportunistically | By next gate |

## 3. Issue Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Open
    Open --> InProgress: owner assigned
    InProgress --> Escalated: beyond owner authority or overdue
    Escalated --> InProgress: decision made
    InProgress --> Resolved: action completed
    Resolved --> Closed: raiser confirms
    Resolved --> InProgress: not effective
    Closed --> [*]
```

## 4. Issue Log

> 📝 **Guidance:** Write the issue so that someone outside the team understands it. Record the decision or action actually taken in "Resolution". If an issue was a materialized risk, link the risk ID.

| ID | Date raised | Raised by | Title | Description and impact | Phase | Category | Priority | Owner | Due date | Status | Related (risk / CR / defect) | Resolution | Closed on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I-001 | YYYY-MM-DD | Test Lead | Integration test environment not ready | Database server not provisioned; 07 start blocked; 6 testers idle | 07 | Environment | P1 | Infra Lead | YYYY-MM-DD | Escalated | R-007 | | |
| I-002 | YYYY-MM-DD | Developer | Ambiguous discount rule | Requirement REQ-F-031 allows two interpretations; affects pricing module design | 04 | Requirements | P2 | BO | YYYY-MM-DD | In progress | — | | |
| I-003 | YYYY-MM-DD | PM | Key reviewer unavailable | Security officer on leave during 03 design review | 03 | Resources | P3 | PM | YYYY-MM-DD | Closed | — | Deputy nominated and briefed | YYYY-MM-DD |

Category values: Requirements, Design, Environment, Resources, Vendor, Process, Decision, Other.

## 5. Weekly Summary

> 📝 **Guidance:** Copy this summary into the [Status report](status-report.md).

| Measure | This week | Last week |
|---|---|---|
| Open issues (total) | {{N}} | {{N}} |
| Open P1 / P2 | {{N}} / {{N}} | {{N}} / {{N}} |
| New this week | {{N}} | {{N}} |
| Closed this week | {{N}} | {{N}} |
| Overdue | {{N}} | {{N}} |
| Average age of open issues (days) | {{N}} | {{N}} |

## 6. Rules

- Every issue has exactly one owner and a due date.
- Overdue P1/P2 issues are escalated automatically according to the [Communication plan](communication-plan.md).
- Issues are never deleted; duplicates are closed with a reference to the surviving ID.
- At each phase gate, open P1/P2 issues are listed in the [Phase gate review record](phase-gate-review-record.md).
