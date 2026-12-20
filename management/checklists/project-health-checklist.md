# Project Health Checklist

[English](project-health-checklist.md) | [日本語](project-health-checklist.ja.md)

Use this checklist for the monthly PMO health check, for an independent assurance review, or when a project shows warning signs (repeated Amber status, rising risk exposure, staff turnover). It is organized by the PMBOK 8th edition performance domains plus quality and delivery practices. IDs continue the PM series from the [Phase gate checklist](phase-gate-checklist.md) and start at PM-101.

- Priority: `Must` items are basic controls whose absence is a serious finding. `Should` items are good practices.
- Result: `OK`, `NG`, or `N/A` (state the reason in Notes).
- Evidence: inspect the artifacts themselves (registers, reports, repository), not only interviews.

## 1. Governance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-101 | The project charter and project management plan are approved and reflect the current situation (updated within the last gate cycle). | Must | | |
| PM-102 | The steering committee meets as planned, and its decisions are recorded with owners in meeting minutes. | Must | | |
| PM-103 | Decision rights and escalation thresholds are defined, and recent escalations followed them. | Should | | |
| PM-104 | Phase gates are held as planned, with signed gate records and tracked conditions. | Must | | |
| PM-105 | Tailoring decisions are documented and still appropriate for the project's size and risk. | Should | | |

## 2. Scope

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-106 | The WBS and WBS dictionary match the current scope baseline; no work is done outside the WBS. | Must | | |
| PM-107 | All changes to baselines go through change requests with impact analysis; the change log is current. | Must | | |
| PM-108 | The number and size of change requests is analyzed for trends (e.g. scope creep from one stakeholder group). | Should | | |
| PM-109 | Requirements traceability is maintained from requirements to design, code, and tests. | Should | | |

## 3. Schedule

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-110 | The schedule has an approved baseline and a forecast updated within the last reporting period. | Must | | |
| PM-111 | The critical path is identified and has been re-checked after the latest schedule update. | Must | | |
| PM-112 | Progress is measured on completed deliverables (not on effort spent or self-reported percentages only). | Should | | |
| PM-113 | External dependencies (partners, infrastructure, procurement) have dates confirmed by the providers. | Should | | |

## 4. Finance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-114 | Actual costs are collected at least monthly and compared with the cost baseline. | Must | | |
| PM-115 | The estimate at completion is updated and within the approved budget, or an escalation has been made. | Must | | |
| PM-116 | Use of contingency reserve is recorded with the reason (risk or change request). | Should | | |

## 5. Stakeholders and Communication

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-117 | The stakeholder register has been reviewed within the last month, and engagement actions are progressing. | Should | | |
| PM-118 | Status reports are issued on schedule, and their RAG status matches the underlying data (no "watermelon" reporting: green outside, red inside). | Must | | |
| PM-119 | The business owner and key users actively participate in reviews and decisions (attendance and sign-off are on time). | Must | | |

## 6. Resources

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-120 | Key roles in the RACI matrix are staffed, and each role has a named deputy. | Must | | |
| PM-121 | Team workload is sustainable (e.g. overtime within policy, no single person on the critical path for several activities). | Should | | |
| PM-122 | Skill gaps identified in planning have training or support actions. | Should | | |
| PM-123 | Vendor performance is monitored against the contract (deliverables, quality, staffing). | Should | | |

## 7. Risk and Issues

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-124 | The risk register is reviewed weekly; every risk has an owner, a response, and a last-review date within two weeks. | Must | | |
| PM-125 | High risks are visible to the steering committee, and their responses are funded. | Must | | |
| PM-126 | Risk exposure trend (burndown) is tracked and is decreasing toward go-live, or the reason is explained. | Should | | |
| PM-127 | Opportunities are identified and managed, not only threats. | Should | | |
| PM-128 | Issues have owners and due dates; overdue P1/P2 issues are escalated. | Must | | |

## 8. Quality and Delivery Practices

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-129 | Reviews are performed with the phase checklists, and review metrics (size, effort, findings) are recorded. | Must | | |
| PM-130 | Defects are managed according to the defect management guideline, including severity, root cause, and injected phase. | Must | | |
| PM-131 | Quality metrics are compared with the quality plan targets, and outliers lead to analysis and action. | Must | | |
| PM-132 | Continuous integration, static analysis, and automated tests run on every change to the main branch. | Should | | |
| PM-133 | Security activities (threat model, secure coding checks, vulnerability scanning) are performed as planned. | Must | | |
| PM-134 | Operations and security representatives are involved in design and release planning, not only at the end. | Should | | |
| PM-135 | Lessons learned are collected at each phase end, and at least one improvement action has been applied. | Should | | |

## 9. Health Summary

> 📝 **Guidance:** Summarize the results for the steering committee. A domain is Red if any `Must` item is `NG` without an agreed recovery action.

| Domain | Status (Green / Amber / Red) | Key findings |
|---|---|---|
| Governance | | |
| Scope | | |
| Schedule | | |
| Finance | | |
| Stakeholders and Communication | | |
| Resources | | |
| Risk and Issues | | |
| Quality and Delivery Practices | | |

## 10. Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers (PMO / independent assessor) | |
| Project manager interviewed | |
| Scope | PM-101 to PM-135; current phase {{PHASE}} |
| Artifacts inspected | {{LIST}} |
| Findings by severity (Critical / High / Medium / Low) | {{N}} / {{N}} / {{N}} / {{N}} |
| Overall health | Green / Amber / Red |
| Decision | No action / Recovery plan required by YYYY-MM-DD / Escalate to steering committee |
| Next review | YYYY-MM-DD |
