# Project Closure Report: AOMS — Aozora Online Order Management System

[English](pm-project-closure-report.md) | [日本語](pm-project-closure-report.ja.md)

> Filled-in example for the fictional AOMS project. Template: [project-closure-report.md](../../management/templates/project-closure-report.md).

| Item | Value |
|---|---|
| Document ID | AOMS-PCR-001 |
| Version | 1.0 |
| Status | Approved |
| Author | Takahashi (PM) |
| Reviewers | Suzuki (PMO), Ito (Business owner), Yamamoto (Ops lead) |
| Approver | Sato (Sponsor) |
| Last updated | 2028-02-25 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2028-02-14 | Takahashi | Initial draft after hypercare end (2028-02-10) |
| 0.9 | 2028-02-21 | Takahashi | Final cost figures after Mirai Systems invoice; benefit data to 2028-02-18 |
| 1.0 | 2028-02-25 | Takahashi | Approved at gate G6 |

## 1. Executive Summary

| Item | Value |
|---|---|
| Project name | AOMS — Aozora Online Order Management System |
| Sponsor | Sato, Executive Officer, Sales Division |
| Project manager | Takahashi |
| Planned period (baseline) | 2027-01-11 to 2028-02-25 |
| Actual period | 2027-01-11 to 2028-02-25 |
| Go-live date | 2028-01-09 (first business day 2028-01-11) |
| Overall assessment | Successful |

Aozora Trading Co., Ltd. (fictional) went live with AOMS on the planned date and closed the project on the planned date. The final cost is JPY 172.8M against the JPY 180M budget; 60% of the contingency reserve was used, mostly for CR-003 (order cut-off 17:00). All delivery objectives (cost, time, release quality) are met. Business benefits are on track but not yet complete: online orders reached 42% in the week of 2028-02-14 against the 60% target for July 2028, and manual entry fell from 240 to about 150 hours per month. One Sev 2 incident occurred during hypercare ([INC-2028-0003](13-incident-postmortem.md)); all its actions are closed. Benefit measurement now passes to the business owner.

## 2. Achievement of Objectives

| Objective (from charter) | Success criterion | Result at closure | Achieved | Benefit owner after closure |
|---|---|---|---|---|
| BEN-01 Reduce manual order entry | 240 h/month → 40 h/month (go-live + 3 months) | About 150 h in the first month (2028-01-11 to 02-10) | Partially (trend positive) | Ito, Head of Sales Administration |
| BEN-02 Reduce order errors | Error rate 3% → 0.5% (go-live + 6 months) | 1.6% overall; 0.3% for online orders | Partially (trend positive) | Ito |
| BEN-03 Later order cut-off (CR-003) | Cut-off 17:00 for next-day delivery | In effect since go-live for online orders | Yes | Ito |
| OBJ-04 Customer adoption | 60% of orders online (go-live + 6 months) | 31% in January; 42% in the week of 2028-02-14 | Partially (trend positive) | Ito |
| PS-01 Deliver within budget | ≤ JPY 180M incl. contingency | JPY 172.8M | Yes | — |
| PS-02 Deliver on time | Go-live 2028-01-09 | 2028-01-09 | Yes | — |
| PS-03 Release quality | 0 open Critical / High defects at G5 | 0 / 0 | Yes | — |

## 3. Performance Against Baselines

### 3.1 Scope

| Item | Baseline | Final | Notes |
|---|---|---|---|
| Functional requirements | 56 | 58 | +2 via CR-003 (cut-off control); verified in system test |
| Approved change requests | — | 2 | CR-001 (iPadOS Safari support, no cost), CR-003 (cut-off 17:00, JPY 6M, +2 weeks to build) |
| Deferred items | — | 2 | CR-002 (customer CSV upload) and CR-006 (customer CSV download) handed to the product backlog |

### 3.2 Schedule

| Milestone | Baseline | Actual | Variance |
|---|---|---|---|
| G0 Charter approved | 2027-01-29 | 2027-01-29 | 0 d |
| G1 Requirements baseline | 2027-03-26 | 2027-03-26 | 0 d |
| G2 Design baseline | 2027-06-18 | 2027-06-18 | 0 d |
| G3 Build complete | 2027-09-24 (re-baselined from 2027-09-10 by CR-003) | 2027-09-24 | 0 d (+14 d vs. original baseline, approved) |
| G4 Test complete | 2027-12-17 | 2027-12-17 | 0 d |
| G5 Go / No-Go | 2028-01-07 | 2028-01-07 | 0 d |
| G6 Closure | 2028-02-25 | 2028-02-25 | 0 d |

### 3.3 Cost

Amounts in JPY million. Budget lines follow the [business case](01-business-case.md); variance = budget − actual.

| Category | Budget | Actual | Variance | Notes |
|---|---|---|---|---|
| Development (Mirai Systems + internal) | 142.0 | 151.3 | −9.3 | CR-003 6.0; performance tuning 1.5; vulnerability fixes 0.8; hypercare fixes (1.0.1, 1.0.2) 1.0 |
| Infrastructure / cloud | 8.0 | 8.6 | −0.6 | Performance environment kept 3 weeks longer |
| Licenses / SaaS | 2.0 | 2.0 | 0.0 | |
| Training and change management | 6.0 | 6.4 | −0.4 | Additional customer webinars |
| Third-party security assessment | 4.0 | 4.5 | −0.5 | Retest after SEC-F-001 / SEC-F-002 fixes |
| Contingency used | 18.0 | 10.8 | — | 60% used (CR-003 6.0, other 4.8); drawn into the lines above |
| **Total** | **180.0** | **172.8** | **+7.2** | Unused contingency 7.2 returned to the Sales Division |

### 3.4 Quality

| Objective (quality plan) | Target | Result |
|---|---|---|
| QO-01 Severe production incidents (hypercare) | 0 Sev 1, ≤ 2 Sev 2 | 0 Sev 1, 1 Sev 2 (INC-2028-0003) |
| QO-02 Requirements verified | 100% Must | 100% (2 with approved deviation, fixed in release 1.0.2) |
| QO-03 Availability in service hours (hypercare) | ≥ 99.5% | 99.98% |
| QO-04 Open Critical/High vulnerabilities | 0 | 0 |

## 4. Handover and Transition

| Item | Received by | Date | Evidence |
|---|---|---|---|
| System operations | IT Operations (Yamamoto) | 2028-02-10 | Signed operations handover; 11 runbooks incl. dead-letter procedure (AI-04) |
| Service level monitoring | IT Operations | 2028-02-10 | Service level definition v1.0; oldest-message-age alert (AI-03) |
| Open defects and known issues | Product team (Ito as product owner) | 2028-02-10 | Backlog: 6 Low vulnerabilities, CR-002, CR-006 |
| Source code and documentation | Maintenance team (Mirai Systems maintenance contract) | 2028-02-10 | Repository tag `aoms-v1.0.2` |
| Benefits measurement | Business owner (Ito) | 2028-02-25 | Benefit tracking plan in the business case |

## 5. Administrative Closure

- [x] All contracts closed; final invoices paid; vendor performance evaluated (Mirai Systems development contract closed 2028-02-18).
- [x] Project accounts and cost codes closed (2028-02-24).
- [x] Team members released and performance feedback given.
- [x] Temporary environments, accounts, and access rights removed (performance and SIT environments deleted 2028-02-16).
- [x] Project records archived in the document repository `projects/AOMS/archive` with retention period 7 years.
- [x] Open risks and issues closed or formally transferred to an owner outside the project (R-03 adoption → Ito).

## 6. Key Lessons Learned

Top lessons (full list in the lessons learned register AOMS-LL-001):

| ID | Lesson | Recommendation |
|---|---|---|
| LL-02 | The ERP specification arrived late (R-01); asynchronous design with a mock kept build on schedule | Fix interface specification dates in an internal agreement; build mocks and contract tests early |
| LL-06 | Order list p95 was 2.8 s in performance round 1 (N+1 query, missing index) | Add query-count checks and production-size data to CI from sprint 1; keep 3 weeks between performance rounds |
| LL-07 | A carrier API timeout retry created a duplicate shipment request | Require idempotency keys for every external "create" API in basic design |
| LL-08 | A cross-company access defect (SEC-F-001) reached the security test despite mitigation R-06 | Make cross-company authorization tests mandatory for each endpoint from sprint 1 |
| LL-09 | The consumer lag alert from ADR-001 did not detect INC-2028-0003 | Test each ADR mitigation against the failure it is meant to catch; classify integration errors at design |

## 7. Outstanding Items

| # | Item | Owner after closure | Due |
|---|---|---|---|
| 1 | Release 1.1 scope (CR-002, CR-006) | Ito (product owner) | 2028-06-30 |
| 2 | Benefit measurement: BEN-01 at go-live + 3 months, BEN-02 and OBJ-04 at go-live + 6 months | Ito | 2028-07-31 |
| 3 | 6 Low vulnerability findings in the backlog | Yamamoto | 2028-04-28 |
| 4 | Decommission fax servers (out of project scope) | Kato (Head of IT Division) | 2028-07-31 |

## 8. Closure Approval

| Role | Name | Date | Signature / approval record |
|---|---|---|---|
| Sponsor | Sato | 2028-02-25 | Approved at G6 (minutes SC-2028-02) |
| Business Owner | Ito | 2028-02-25 | Approved; accepts benefit ownership |
| Operations Lead | Yamamoto | 2028-02-25 | Approved; operations accepted 2028-02-10 |
| Project Manager | Takahashi | 2028-02-25 | Submitted |
