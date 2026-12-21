# Release Burnup: {{RELEASE_NAME}}

[English](release-burnup.md) | [日本語](release-burnup.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-RBU-001 |
| Version | 0.1 |
| Status | Draft / Current |
| Author | {{SCRUM_MASTER}} |
| Reviewers | Product Owner, PM |
| Approver | {{PRODUCT_OWNER}} |
| Last updated | YYYY-MM-DD (after sprint {{N}} review) |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Release Overview

> 📝 **Guidance:** Update this document after every sprint review. A burnup shows both progress (done) and scope change (total scope) on one chart, which a burndown hides. Use it in the [status report](../../management/templates/status-report.md) and at the release decision.

| Item | Value |
|---|---|
| Release | R1 |
| Release goal | Example: Pilot customers order and reorder online with correct delivery dates |
| Target date / window | YYYY-MM-DD (end of sprint 8) |
| Sprint length | 2 weeks |
| Unit of measure | Story points (items meeting the DoD only) |
| Release scope baseline | 200 points at sprint 1 planning |

## 2. Burnup Chart

> 📝 **Guidance:** The first line is the total release scope; the second is the cumulative done points. Replace the example data. Count only items accepted at the sprint review.

```mermaid
xychart-beta
    title "Release R1 burnup (example)"
    x-axis [S1, S2, S3, S4, S5, S6]
    y-axis "Story points" 0 --> 250
    line [200, 200, 215, 220, 230, 230]
    line [24, 51, 79, 104, 127, 153]
```

Legend: upper line = total scope; lower line = cumulative done.

## 3. Velocity and Scope Change

| Sprint | Planned points | Done points | Cumulative done | Total scope | Scope change | Note |
|---|---|---|---|---|---|---|
| S1 | 26 | 24 | 24 | 200 | — | |
| S2 | 28 | 27 | 51 | 200 | 0 | |
| S3 | 28 | 28 | 79 | 215 | +15 | Cut-off change added (approved change request) |
| S4 | 28 | 25 | 104 | 220 | +5 | Sprint review feedback |
| S5 | 28 | 23 | 127 | 230 | +10 | Security finding from threat model update |
| S6 | 27 | 26 | 153 | 230 | 0 | |

| Measure | Value |
|---|---|
| Average velocity (last 3 sprints) | 24.7 |
| Lowest / highest velocity (last 3 sprints) | 23 / 26 |
| Sprint goal success rate | 5 / 6 (83%) |
| Scope growth since baseline | +30 points (+15%) |

## 4. Forecast Range

> 📝 **Guidance:** Forecast with a range, never a single date. Divide the remaining scope by the lowest and highest recent velocity. If the scope keeps growing, add the average scope growth per sprint to the remaining work. State the assumptions.

| Item | Pessimistic | Expected | Optimistic |
|---|---|---|---|
| Velocity used | 23 | 24.7 | 26 |
| Remaining points | 77 | 77 | 77 |
| Sprints needed | 3.3 → 4 | 3.1 → 4 | 3.0 → 3 |
| Forecast completion | End of S10 | End of S10 | End of S9 |

| Item | Value |
|---|---|
| Target | End of S8 |
| Gap | 1–2 sprints late at current scope |
| Options for the Product Owner | Remove or defer ~25–50 points of lower-value items; or move the target date via change control |
| Assumptions | Team size stable; no new scope; holidays in S8 reduce capacity by 10% |

## 5. Release Readiness

> 📝 **Guidance:** Track the release-level Definition of Done in parallel with the burnup. Feature completion alone does not make a release ready. Link the evidence.

| Release DoD item | Status | Planned date | Evidence |
|---|---|---|---|
| DOD-R01 External integration test | Not started / In progress / Done | YYYY-MM-DD | |
| DOD-R02 Performance test | | | |
| DOD-R03 Vulnerability assessment | | | |
| DOD-R04 System integration test and user acceptance | | | |
| DOD-R05 Runbook rehearsal | | | |
| DOD-R06 Operations handover | | | |
| DOD-R07 Go-live checklist (gate G5) | | | |

| Item | Value |
|---|---|
| Open Severity 1/2 defects | 0 |
| Escaped defects (last 3 sprints) | 2, 1, 1 |
| Overall release readiness | Green / Amber / Red |
| Decision requested | Example: Product Owner to confirm scope cut by the S7 review |
