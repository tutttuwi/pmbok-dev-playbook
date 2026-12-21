# Sprint Plan: Sprint {{N}}

[English](sprint-plan.md) | [日本語](sprint-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SPP-{{NN}} |
| Version | 0.1 |
| Status | Draft / Agreed |
| Author | {{SCRUM_MASTER}} |
| Reviewers | Developers |
| Approver | {{PRODUCT_OWNER}} |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Sprint Overview

> 📝 **Guidance:** Fill in this document during sprint planning, or export it from the backlog tool. Keep it to one page. The plan belongs to the Developers; the Product Owner agrees the sprint goal.

| Item | Value |
|---|---|
| Sprint | Sprint {{N}} |
| Period | YYYY-MM-DD to YYYY-MM-DD (10 working days) |
| Release | R1 |
| Sprint review | YYYY-MM-DD hh:mm |
| Retrospective | YYYY-MM-DD hh:mm |
| Previous sprint | Velocity {{V}} points; goal met / not met |

## 2. Sprint Goal

> 📝 **Guidance:** One sentence describing the value of the increment, not a list of stories. The goal gives the Developers flexibility: if work turns out bigger than expected, they negotiate scope with the Product Owner while still meeting the goal.

**Sprint goal:** {{SPRINT_GOAL}}

Example: A pilot buyer can reorder from order history and see the correct delivery date before and after the cut-off time.

| Item | Value |
|---|---|
| Product goal / release goal supported | PG-01 / R1 |
| How we will show it at the review | Live demo on the test environment with pilot data |

## 3. Capacity

> 📝 **Guidance:** Plan from availability, not from wishes. Subtract holidays, ceremonies, support duty, and refinement time. Use the average of the last three sprints' velocity as a guide, adjusted by the capacity ratio.

| Member | Role | Available days | Planned absence | Focus factor | Capacity (days) |
|---|---|---|---|---|---|
| {{NAME}} | Developer (backend) | 10 | 1 day leave | 0.7 | 6.3 |
| {{NAME}} | Developer (frontend) | 10 | | 0.7 | 7.0 |
| {{NAME}} | Developer (test) | 10 | | 0.7 | 7.0 |
| **Total** | | | | | **20.3** |

| Item | Value |
|---|---|
| Average velocity (last 3 sprints) | 30 points |
| Capacity ratio vs normal sprint | 95% |
| Planned forecast for this sprint | 28 points |
| Reserved for refinement / support | 10% / 1 day support rotation |

## 4. Selected Product Backlog Items

> 📝 **Guidance:** List the items in backlog order. Every item must meet the [Definition of Ready](definition-of-ready.md). Mark items that are critical to the sprint goal. Include enablers, defects, and improvement actions from the last retrospective.

| Order | ID | Title | Type | Points | Goal-critical | NFR tags | Requirement ID |
|---|---|---|---|---|---|---|---|
| 1 | US-021 | Reorder from history | Story | 5 | Yes | `perf`, `security` | FR-ORD-002 |
| 2 | US-024 | Cut-off control on delivery date | Story | 8 | Yes | | FR-ORD-003 |
| 3 | EN-007 | Add idempotency key to order API | Enabler | 3 | No | `security` | FR-ORD-001 |
| 4 | RA-12 | Retrospective action: stabilize flaky UI tests | Improvement | 2 | No | | — |
| 5 | US-025 | Favorites list | Story | 5 | No | `a11y` | FR-ORD-002 |
| 6 | US-026 | Change an order before the cut-off | Story | 5 | No | | FR-ORD-004 |
| | | **Total** | | **28** | | | |

## 5. Sprint Backlog Breakdown (Optional)

> 📝 **Guidance:** Developers break items into tasks during planning or in the first days. Keep tasks small (≤ 1 day). Tracking at task level is optional; many teams track only items on the board.

| Item | Task | Owner | Estimate (h) |
|---|---|---|---|
| US-021 | Reorder API endpoint and tests | | 6 |
| US-021 | Reorder button and cart UI | | 8 |

## 6. Dependencies and Risks

> 📝 **Guidance:** List what could prevent the sprint goal. Risks with impact beyond the sprint go to the [risk register](../../management/templates/risk-register.md).

| ID | Dependency / risk | Impact on sprint goal | Mitigation | Owner |
|---|---|---|---|---|
| SR-01 | Stock inquiry stub (IF-002) not updated for discontinued items | AC-02 of US-021 cannot be demonstrated | Extend the stub ourselves by day 3 | Tech Lead |
| SR-02 | | | | |

## 7. Definition of Done and Agreements

| Item | Value |
|---|---|
| DoD version applied | {{PROJECT}}-DOD-001 v{{X}} |
| Special agreements this sprint | Example: pair review on all `security` items |
| Demo environment | Test environment, build from main at YYYY-MM-DD 12:00 |

## 8. Agreement

| Role | Name | Date |
|---|---|---|
| Product Owner | | YYYY-MM-DD |
| Developers (representative) | | YYYY-MM-DD |
| Scrum Master | | YYYY-MM-DD |
