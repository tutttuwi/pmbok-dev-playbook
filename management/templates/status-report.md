# Project Status Report

[English](status-report.md) | [日本語](status-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-STR-{{YYYYWW}} |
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

## 1. Summary

> 📝 **Guidance:** The reader should understand the project's health from this section alone. State facts and the forecast, not effort spent. If anything is Amber or Red, say what you need from the reader.

| Item | Value |
|---|---|
| Reporting period | YYYY-MM-DD to YYYY-MM-DD |
| Current phase | e.g. 07 Integration Test |
| Next gate | e.g. G4 Test complete, baseline YYYY-MM-DD, forecast YYYY-MM-DD |
| Overall status | Green / Amber / Red |
| Trend vs last period | Improving / Stable / Worsening |

**Key message:** {{ONE_TO_THREE_SENTENCES}}

**Decisions or support needed:** {{REQUESTS}}

## 2. RAG Status by Area

> 📝 **Guidance:** Use the RAG definitions below consistently. A status that stays Amber for three periods without a recovery plan should become Red.

| Area | Status | Last period | Comment |
|---|---|---|---|
| Schedule | Amber | Green | Integration test start slipped 4 days (I-001); critical path float now 0 |
| Cost | Green | Green | Within budget; contingency remaining 62% |
| Scope | Green | Green | 1 CR approved this period (CR-007) |
| Quality | Amber | Amber | Defect density in 07 above target for module ORD |
| Risk | Green | Amber | R-005 reduced after partner confirmed sandbox date |
| Resources | Green | Green | |
| Stakeholders | Green | Green | |

RAG definitions:

| Status | Meaning |
|---|---|
| Green | On track; no intervention required |
| Amber | At risk; deviation within tolerance, recovery plan owned by PM |
| Red | Off track; tolerance exceeded or gate at risk, steering committee decision needed |

## 3. Progress

| Deliverable / work package | Planned % | Actual % | Forecast finish | Comment |
|---|---|---|---|---|
| Integration test specification | 100 | 100 | Done | |
| Integration test execution | 40 | 25 | YYYY-MM-DD | Environment delay |
| External interface stub | 100 | 80 | YYYY-MM-DD | |

### 3.1 Milestones

| Milestone | Baseline | Forecast | Variance | Status |
|---|---|---|---|---|
| G3 Build complete | YYYY-MM-DD | YYYY-MM-DD (actual) | 0 | Done |
| G4 Test complete | YYYY-MM-DD | YYYY-MM-DD | +4 d | Amber |

## 4. Earned Value (Optional)

> 📝 **Guidance:** Use EVM when the budget is tracked by work package. Otherwise delete this section. SPI or CPI below 0.9 should trigger a recovery plan.

| Measure | Value | Meaning |
|---|---|---|
| Planned value (PV) | {{AMOUNT}} | Budgeted cost of work scheduled to date |
| Earned value (EV) | {{AMOUNT}} | Budgeted cost of work actually completed |
| Actual cost (AC) | {{AMOUNT}} | Cost actually spent |
| SPI = EV / PV | 0.92 | < 1.0 means behind schedule |
| CPI = EV / AC | 1.03 | < 1.0 means over budget |
| Estimate at completion (EAC = BAC / CPI) | {{AMOUNT}} | Forecast total cost |

## 5. Quality

| Measure | Target | Actual | Comment |
|---|---|---|---|
| Test cases executed | 400 | 160 | |
| Test pass rate | >= 95% | 91% | |
| Open defects (Critical / High) | 0 / <= 5 | 0 / 7 | Module ORD |
| Defect density (defects / KLOC) | 1.0-3.0 | 3.4 | See [Quality management plan](quality-management-plan.md) |

## 6. Top Risks and Issues

| ID | Title | Score / priority | Owner | Action this period | Status |
|---|---|---|---|---|---|
| R-005 | Partner sandbox availability | 15 to 8 | PM | Date confirmed in writing | Open |
| I-001 | Integration test environment | P1 | Infra Lead | Escalated to IT Head | Escalated |

Full details: [Risk register](risk-register.md), [Issue log](issue-log.md).

## 7. Changes

| CR ID | Title | Decision | Impact |
|---|---|---|---|
| CR-007 | CSV export on order list | Approved | +5 d non-critical, 8 pd |

## 8. Next Period

- Complete integration test cycle 1 for modules ORD and INV.
- Run G4 readiness pre-check with PMO.
- {{ACTIVITY}}

## 9. Recovery Plan (when Amber or Red)

| Problem | Recovery action | Owner | Expected effect | Due |
|---|---|---|---|---|
| Integration test 4 days late | Add evening test shift for two weeks; prioritize critical-path scenarios | Test Lead | Recover 3 days | YYYY-MM-DD |
