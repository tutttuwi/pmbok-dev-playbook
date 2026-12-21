# Go-Live Checklist: AOMS 1.0.0

[English](12-go-live-checklist.md) | [日本語](12-go-live-checklist.ja.md)

> Filled-in example for the fictional AOMS project. Template: [go-live-checklist.md](../../phases/12-release/checklists/go-live-checklist.md).

Used in the Go/No-Go meeting for gate G5 on 2028-01-07. Items marked "Final" were re-confirmed on 2028-01-09 at 08:45, before cutover step C-01 of the [release runbook](12-release-runbook.md).

- Priority: `Must` = any NG means No-Go unless the sponsor accepts the risk; `Should` = NG requires a mitigation.
- Result: `OK`, `NG`, or `N/A`. Severity 1/2 = Critical/High in the AOMS defect classification.

## 1. Quality and Test Completion

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-101 | System integration test and UAT are complete and signed off by the business owner. | Must | OK | [System test report](11-system-test-report.md) AOMS-SIT-003 (2027-12-10); UAT 2027-12-13 to 12-16 signed off by Ito on 12-16; G4 passed 2027-12-17. |
| REL-102 | No open Severity 1/2 defects; open Severity 3/4 defects are listed with workarounds. | Must | OK | 0 Critical / High. 4 Medium and 9 Low open, each with workaround, in known issues list KI v1.4 (down from 5 / 12 at SIT exit). |
| REL-103 | Performance test results meet the agreed targets, or deviations are accepted in writing. | Must | OK | [Performance test report](09-performance-test-report.md): 6 of 6 SLOs met in round 2. Condition PR-02 (scheduled pre-scaling 07:30–10:30) configured and verified 2028-01-05. |
| REL-104 | No open Critical/High vulnerabilities; residual risks are accepted by the security lead. | Must | OK | [Vulnerability assessment report](10-vulnerability-assessment-report.md): 0 Critical / High open; 2 Medium + 6 Low in backlog. Confirmed by Nakamura. |
| REL-105 | The release candidate deployed to production is byte-identical to the tested artifact (hash verified). | Must | OK | v1.0.0 is the retag of v1.0.0-rc.7 (UAT fixes, regression passed 2027-12-22); image digest matched in C-04. |

## 2. Cutover Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-106 | The final rehearsal (cutover and rollback) completed within the window, and the runbook was updated with actual times. | Must | OK | Rehearsal 2 on 2027-12-18: cutover 4:40 plus rollback drill 1:10, within the 9-hour window. Runbook v1.2. |
| REL-107 | Runbook version used for the cutover is approved and distributed to all operators. | Must | OK | AOMS-REL-002 v1.2 approved 2027-12-20, distributed 2028-01-05. |
| REL-108 | Operators, verifiers, decision makers, and their deputies are available for the whole window (Final). | Must | OK | Roster includes ERP on-call and carrier on-call. Roll call 08:45 complete. |
| REL-109 | Production access for operators is granted, time-limited, and tested (Final). | Must | OK | Privileged access 2028-01-09 08:00–20:00; login tested 08:30. |
| REL-110 | Full backup is taken and restore has been verified (Final). | Must | OK | Backup `aoms-prod-20280109-0830`; restore procedure verified on 2028-01-08. |
| REL-111 | Rollback criteria, decision points, and the point of no return are understood by all decision makers. | Must | OK | DP1–DP3 and latest rollback start 16:30 walked through in the G5 meeting. Rollback has no customer impact (fax and e-mail continue). |
| REL-112 | Change request for the release is approved by the change authority. | Must | OK | CHG-2028-0012 approved by the change advisory board on 2028-01-05. |

## 3. Data Migration

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-113 | Pre-load of migration data is complete, and reconciliation of the pre-load passed. | Must | OK | Product images and catalog text (11,860 products) pre-loaded 2028-01-06; reconciliation passed. Masters are loaded on the day (C-06), rehearsed twice. |
| REL-114 | Source system update freeze is agreed with users and scheduled. | Must | OK | ERP customer master freeze from 2028-01-08 18:00 until DP2, agreed with sales administration and the ERP team. |
| REL-115 | Business owner has agreed the reconciliation report format and who signs it on the night. | Should | OK | Report R-01 to R-08; signed by Ito at DP2. |

## 4. Operational Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-116 | Monitoring and alerting for the new release are active and routed to the on-call team. | Must | OK | Alerts: availability, p95 latency, 5xx rate, ERP queue depth (> 100 messages for 10 min), ERP consumer lag (> 5 min, ADR-001), dead-letter queue, batch failure. Routed to Ops on-call. |
| REL-117 | Operations procedures (start/stop, recovery, job operation) are available to Ops. | Must | OK | 11 runbooks (OPS-RB-01 to 11) handed over; 17 corrections from SIT applied. One missing contact number found in the review and fixed on 2028-01-07. |
| REL-118 | Job schedule changes are registered and reviewed in the job scheduler. | Must | OK | IF-004 daily 05:00, scheduled scaling 07:30 / 10:30, login activation e-mail job 2028-01-10 10:00. |
| REL-119 | Hypercare roster, triage meeting, and emergency fix path are in place. | Must | OK | Hypercare 2028-01-11 to 02-10; daily triage 10:30; hotfix pipeline with same-day approval by PM and Ops lead. |
| REL-120 | Capacity (compute, storage, licenses, rate limits of external APIs) is confirmed for expected peak load. | Should | OK | Sized per performance test (2.4× headroom); carrier production limit 20 req/s confirmed; e-mail quota 10,000 per day. |
| REL-121 | Certificates, domains, and external endpoints are valid beyond the hypercare period. | Should | OK | TLS certificate valid to 2028-12-31; carrier API key to 2029-01-31. |

## 5. Business and Stakeholder Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-122 | User training is complete, and manuals / FAQ are published. | Must | OK | 40 sales-admin staff trained by 2027-12-20. Customer guide, FAQ, and video published; customer webinars 2028-01-11 to 01-21 (dates added to FAQ after review). |
| REL-123 | Help desk is briefed on changes, known issues, and escalation paths. | Must | OK | Sales administration (first-line help desk) briefed 2028-01-06 with KI v1.4. |
| REL-124 | Partner systems have confirmed their readiness and contacts for the cutover night. | Must | OK | ERP team and carrier confirmed on-call contacts. Carrier confirmed activation of allow-list #FW-311 on the morning of 2028-01-09. |
| REL-125 | Release announcement and outage notice have been sent as per the communication plan. | Must | OK | Invitation waves announcing the go-live date sent to 812 customer companies from 2027-12-20 (letter and e-mail); login activation e-mails scheduled. |
| REL-126 | Business contingency (manual workaround) is prepared in case of rollback. | Should | OK | Fax and e-mail ordering continues in parallel for 6 months; no change needed if rolled back. |
| REL-127 | Legal, regulatory, or contractual conditions for go-live (e.g. privacy notice, acceptance inspection) are satisfied. | Should | OK | Privacy notice and terms of use approved by Legal on 2027-12-15; acceptance inspection of Mirai Systems deliverables 2027-12-24. |

## 6. Decision

| Item | Value |
|---|---|
| Meeting date / time | 2028-01-07 15:00 |
| Attendees | Sato (Sponsor), Takahashi (PM), Ito (Business owner), Watanabe, Kobayashi, Yamamoto, Nakamura, ERP team manager, Mirai Systems PM |
| Must items NG | 0 |
| Accepted risks (ID, reason, accepted by) | None. Workarounds for SIT-D-061 and SIT-D-070 were approved by Ito on 2027-12-10 |
| Decision | Go |
| Conditions and deadline | None. Follow-up: carrier allow-list #FW-311 checked in runbook step C-09 |
| Final check before start (time, by) | 2028-01-09 08:45, Takahashi and Yamamoto: all Final items OK |

## Review Record

| Item | Value |
|---|---|
| Review date | 2028-01-07 |
| Reviewers | Sato, Takahashi, Ito, Watanabe, Kobayashi, Yamamoto, Nakamura |
| Scope (release ID and version) | AOMS-R1, v1.0.0 |
| Defects found | Critical: 0 / Major: 0 / Minor: 2 (REL-117 missing contact number; REL-122 webinar dates missing in FAQ — both fixed 2028-01-07) |
| Decision | Go |
| Conditions / follow-up | Carrier allow-list activation on cutover day (C-09) |
