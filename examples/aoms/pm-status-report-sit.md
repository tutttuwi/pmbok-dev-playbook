# Project Status Report: AOMS, Week of 2027-11-22

[English](pm-status-report-sit.md) | [日本語](pm-status-report-sit.ja.md)

> Filled-in example for the fictional AOMS project. Template: [status-report.md](../../management/templates/status-report.md).

| Item | Value |
|---|---|
| Document ID | AOMS-STR-202747 |
| Version | 1.0 |
| Status | Approved |
| Author | Suzuki (PMO) |
| Reviewers | Kobayashi (QA lead), Watanabe (Architect / Tech lead) |
| Approver | Takahashi (PM) |
| Last updated | 2027-11-26 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-11-26 | Suzuki | Initial draft from SIT dashboard and cost report |
| 1.0 | 2027-11-26 | Suzuki | Approved by PM; sent to steering committee |

## 1. Summary

| Item | Value |
|---|---|
| Reporting period | 2027-11-22 to 2027-11-26 (SIT week 4 of 6) |
| Current phase | 11 System Integration Test |
| Next gate | G4 Test complete, baseline 2027-12-17, forecast 2027-12-17 |
| Overall status | Amber |
| Trend vs last period | Improving |

**Key message:** System integration test is 6 scenarios behind plan (104 of 110 executed) and the pass rate is 92.3% against a 95% target, mainly because of two High defects in changing an order after the ERP has accepted it. Fixes are agreed with the ERP team and re-test is planned for 2027-11-29. New defects are falling (10 this week, 18 last week). G4 remains forecast on baseline.

**Decisions or support needed:** Ito (Business owner): confirm the 6 sales-admin key users for UAT on 2027-12-13 to 12-16 by 2027-11-30 (risk R-05).

## 2. RAG Status by Area

| Area | Status | Last period | Comment |
|---|---|---|---|
| Schedule | Green | Green | SIT 6 scenarios behind plan; recoverable in W5 (see §9). Float to G4: 5 business days |
| Cost | Green | Green | CPI 0.99; contingency remaining JPY 9.7M of 18M (54%) |
| Scope | Green | Green | CR-006 (customer CSV download) deferred to release 1.1; no baseline change |
| Quality | Amber | Amber | Pass rate 92.3% (target ≥ 95%); 2 High open (SIT-D-052, SIT-D-058) |
| Risk | Amber | Green | New R-14: carrier production allow-list needs 4 weeks; R-07 master data defects found in SIT |
| Resources | Green | Green | One additional Mirai Systems tester joined for W4–W6 |
| Stakeholders | Green | Green | Customer invitation plan (wave 1: top 200 customers) approved by sales management |

RAG definitions:

| Status | Meaning |
|---|---|
| Green | On track; no intervention required |
| Amber | At risk; deviation within tolerance, recovery plan owned by PM |
| Red | Off track; tolerance exceeded or gate at risk, steering committee decision needed |

## 3. Progress

| Deliverable / work package | Planned % | Actual % | Forecast finish | Comment |
|---|---|---|---|---|
| SIT execution (141 scenarios) | 78 | 74 | 2027-12-10 | 110 planned / 104 executed |
| UAT preparation (scenarios, participants) | 60 | 60 | 2027-12-10 | |
| Release runbook and rehearsal 1 | 50 | 40 | 2027-12-04 | Runbook v0.1 issued 2027-11-19 |
| Operations handover (runbooks, monitoring) | 70 | 65 | 2027-12-17 | |
| Customer onboarding materials (guide, FAQ, video) | 50 | 55 | 2027-12-17 | |

### 3.1 Milestones

| Milestone | Baseline | Forecast | Variance | Status |
|---|---|---|---|---|
| G3 Build complete | 2027-09-24 | 2027-09-24 (actual) | 0 | Done |
| G4 Test complete | 2027-12-17 | 2027-12-17 | 0 | Amber |
| G5 Go / No-Go | 2028-01-07 | 2028-01-07 | 0 | Green |
| Cutover | 2028-01-09 | 2028-01-09 | 0 | Green |

## 4. Earned Value (Optional)

Budget at completion (BAC) is the cost baseline of JPY 170.3M: JPY 162M base, plus JPY 6M for CR-003, plus JPY 2.3M of contingency used for performance tuning and vulnerability fixes.

| Measure | Value | Meaning |
|---|---|---|
| Planned value (PV) | JPY 148.6M | Budgeted cost of work scheduled to date |
| Earned value (EV) | JPY 145.7M | Budgeted cost of work actually completed |
| Actual cost (AC) | JPY 147.2M | Cost actually spent |
| SPI = EV / PV | 0.98 | < 1.0 means behind schedule |
| CPI = EV / AC | 0.99 | < 1.0 means over budget |
| Estimate at completion (EAC = BAC / CPI) | JPY 172.1M | Forecast total cost; within the JPY 180M budget |

## 5. Quality

| Measure | Target | Actual | Comment |
|---|---|---|---|
| SIT scenarios executed (cumulative) | 110 | 104 | |
| SIT pass rate (passed / executed) | >= 95% | 92.3% (96 / 104) | 8 failed scenarios, 6 linked to SIT-D-052 / SIT-D-058 |
| Open defects (Critical / High) | 0 / <= 3 | 0 / 2 | 24 open in total (0 / 2 / 11 / 11 by severity) |
| SIT defect density (defects / KLOC) | 0.5-1.5 at SIT end | 0.75 (64 / 85) | Quality management plan AOMS-QMP-001 |

## 6. Top Risks and Issues

| ID | Title | Score / priority | Owner | Action this period | Status |
|---|---|---|---|---|---|
| R-14 | Carrier production allow-list (#FW-311) needs 4 weeks | 12 (new) | Takahashi | Request submitted 2027-11-19; carrier to confirm activation date | Open |
| R-07 | Master data quality (ERP customer master) | 9 to 6 | Ito | 8 master-data defects in SIT; cleansing 92% complete, due 2027-11-30 | Open |
| R-03 | Customer adoption below 60% | 10 | Ito | Invitation waves approved; sales visits to top 200 customers started | Open |
| I-15 | Order change after ERP acceptance fails (SIT-D-052, SIT-D-058) | P1 | Watanabe | Rule clarified in requirements v1.3; fix agreed with ERP team | In progress |

Full details: [Risk register](pm-risk-register.md); issue log AOMS-ISS-001.

## 7. Changes

| CR ID | Title | Decision | Impact |
|---|---|---|---|
| CR-006 | Customer CSV download of order history | Deferred to release 1.1 | No baseline impact; added to product backlog |

## 8. Next Period

- Execute 24 scenarios (cumulative target 130) and re-test SIT-D-052 and SIT-D-058 on 2027-11-29.
- Brief UAT participants on 2027-12-01; finalize runbook v1.0 for rehearsal 1 on 2027-12-04.
- Run G4 readiness pre-check with PMO on 2027-12-08.

## 9. Recovery Plan (when Amber or Red)

| Problem | Recovery action | Owner | Expected effect | Due |
|---|---|---|---|---|
| Pass rate 92.3% and 2 High defects open | Fix SIT-D-052 / SIT-D-058 by 2027-11-26; ERP team member joins daily triage; re-test 2027-11-29 | Watanabe | Pass rate ≥ 95% at end of W5 | 2027-11-30 |
| Execution 6 scenarios behind plan | Additional Mirai Systems tester runs IF-003 scenarios in parallel | Kobayashi | Within 2 scenarios of plan at end of W5 | 2027-12-03 |
