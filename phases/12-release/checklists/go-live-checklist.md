# Go-Live Checklist

[English](go-live-checklist.md) | [日本語](go-live-checklist.ja.md)

Use this checklist in the Go/No-Go meeting (1-3 business days before cutover) and re-confirm the items marked "Final" just before the cutover starts. Each item needs evidence (document, report, or name of the confirming person) in the Notes column.

- Priority: `Must` = any NG means No-Go unless the sponsor explicitly accepts the risk and records it; `Should` = NG requires a mitigation.
- Result: `OK`, `NG`, or `N/A`.
- IDs start at REL-101 to keep them distinct from the [release review checklist](review-checklist.md).

## 1. Quality and Test Completion

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-101 | System integration test and UAT are complete and signed off by the business owner. | Must | | |
| REL-102 | No open Severity 1/2 defects; open Severity 3/4 defects are listed with workarounds. | Must | | |
| REL-103 | Performance test results meet the agreed targets, or deviations are accepted in writing. | Must | | |
| REL-104 | No open Critical/High vulnerabilities; residual risks are accepted by the security lead. | Must | | |
| REL-105 | The release candidate deployed to production is byte-identical to the tested artifact (hash verified). | Must | | |

## 2. Cutover Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-106 | The final rehearsal (cutover and rollback) completed within the window, and the runbook was updated with actual times. | Must | | |
| REL-107 | Runbook version used for the cutover is approved and distributed to all operators. | Must | | |
| REL-108 | Operators, verifiers, decision makers, and their deputies are available for the whole window (Final). | Must | | |
| REL-109 | Production access for operators is granted, time-limited, and tested (Final). | Must | | |
| REL-110 | Full backup is taken and restore has been verified (Final). | Must | | |
| REL-111 | Rollback criteria, decision points, and the point of no return are understood by all decision makers. | Must | | |
| REL-112 | Change request for the release is approved by the change authority. | Must | | |

## 3. Data Migration

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-113 | Pre-load of migration data is complete, and reconciliation of the pre-load passed. | Must | | |
| REL-114 | Source system update freeze is agreed with users and scheduled. | Must | | |
| REL-115 | Business owner has agreed the reconciliation report format and who signs it on the night. | Should | | |

## 4. Operational Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-116 | Monitoring and alerting for the new release are active and routed to the on-call team. | Must | | |
| REL-117 | Operations procedures (start/stop, recovery, job operation) are available to Ops. | Must | | |
| REL-118 | Job schedule changes are registered and reviewed in the job scheduler. | Must | | |
| REL-119 | Hypercare roster, triage meeting, and emergency fix path are in place. | Must | | |
| REL-120 | Capacity (compute, storage, licenses, rate limits of external APIs) is confirmed for expected peak load. | Should | | |
| REL-121 | Certificates, domains, and external endpoints are valid beyond the hypercare period. | Should | | |

## 5. Business and Stakeholder Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-122 | User training is complete, and manuals / FAQ are published. | Must | | |
| REL-123 | Help desk is briefed on changes, known issues, and escalation paths. | Must | | |
| REL-124 | Partner systems have confirmed their readiness and contacts for the cutover night. | Must | | |
| REL-125 | Release announcement and outage notice have been sent as per the communication plan. | Must | | |
| REL-126 | Business contingency (manual workaround) is prepared in case of rollback. | Should | | |
| REL-127 | Legal, regulatory, or contractual conditions for go-live (e.g. privacy notice, acceptance inspection) are satisfied. | Should | | |

## 6. Decision

| Item | Value |
|---|---|
| Meeting date / time | YYYY-MM-DD hh:mm |
| Attendees | |
| Must items NG | 0 |
| Accepted risks (ID, reason, accepted by) | |
| Decision | Go / Conditional Go / No-Go |
| Conditions and deadline | |
| Final check before start (time, by) | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers | |
| Scope (release ID and version) | |
| Defects found | Critical: 0 / Major: 0 / Minor: 0 |
| Decision | Go / Conditional Go / No-Go |
| Conditions / follow-up | |
