# Sprint Review Record: Sprint {{N}}

[English](sprint-review-record.md) | [日本語](sprint-review-record.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SRV-{{NN}} |
| Version | 0.1 |
| Status | Draft / Final |
| Author | {{SCRUM_MASTER}} |
| Reviewers | Product Owner, Developers |
| Approver | {{PRODUCT_OWNER}} |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Summary

> 📝 **Guidance:** The sprint review is a working session to inspect the increment and adapt the product backlog — not a sign-off meeting. Write the summary so that stakeholders who missed the review understand the outcome in one minute. Use the [sprint review checklist](../checklists/sprint-review-checklist.md) to prepare.

| Item | Value |
|---|---|
| Sprint | Sprint {{N}} (YYYY-MM-DD to YYYY-MM-DD) |
| Review date / time | YYYY-MM-DD hh:mm–hh:mm |
| Sprint goal | {{SPRINT_GOAL}} |
| Sprint goal met? | Met / Partially met / Not met |
| Planned / done points | 28 / 23 |
| Increment version | Build {{BUILD_ID}} on the test environment |
| Release decision | Not yet / Release to {{ENVIRONMENT}} |

## 2. Attendees

| Name | Role | Organization |
|---|---|---|
| | Product Owner | |
| | Scrum Master | |
| | Developers | |
| | Stakeholder (business user) | |

## 3. Increment Demonstration Results

> 📝 **Guidance:** Record what was shown and how stakeholders reacted. Demonstrate only items that meet the [Definition of Done](definition-of-done.md), on an integrated environment, not on a developer's machine.

| ID | Title | Demonstrated by | Scenario shown | Result | Comment |
|---|---|---|---|---|---|
| US-021 | Reorder from history | | AC-01 to AC-03 with pilot data | Worked as expected | Users asked for a "reorder last order" shortcut |
| US-024 | Cut-off control on delivery date | | Before / after 15:00 | Worked as expected | |

## 4. Accepted and Not Accepted Items

> 📝 **Guidance:** An item is accepted only when it meets its acceptance criteria and the DoD. Items not accepted return to the product backlog with the reason; they are not counted in velocity.

| ID | Points | Status | Reason (if not accepted) | Next step |
|---|---|---|---|---|
| US-021 | 5 | Accepted | | |
| US-024 | 8 | Accepted | | |
| EN-007 | 3 | Accepted | | |
| RA-12 | 2 | Accepted | | |
| US-025 | 5 | Accepted | | |
| US-026 | 5 | Not accepted | Integration test with the stock stub fails intermittently (DOD-S04 not met) | Back to backlog, top priority |

## 5. DoD Compliance of the Increment

| Sprint-level DoD item | Status | Evidence / note |
|---|---|---|
| DOD-I02 Deployed to test environment by the pipeline | OK | Pipeline run #{{N}} |
| DOD-I03 Regression suite green | OK | |
| DOD-I04 Performance smoke within budget | OK / NG | Order list p95 1.3 s (budget 2.0 s) |
| DOD-I05 No open Severity 1/2 defects | OK | |
| DOD-I06 No unaccepted Critical/High dependency vulnerabilities | OK | |

## 6. Stakeholder Feedback and Backlog Changes

> 📝 **Guidance:** Capture every piece of feedback and decide where it goes. The Product Owner decides the order; changes to the release goal, budget, or contract scope go through [change control](../../management/templates/change-request.md).

| No. | Feedback | From | Decision | Backlog item |
|---|---|---|---|---|
| 1 | Add "reorder last order" shortcut on the top page | Business user | New item, order after US-030 | US-031 (new) |
| 2 | Show the cut-off time in the header all day | Sales admin | Accepted into existing item | US-024 refined |
| 3 | | | Rejected / Deferred (reason) | |

## 7. Release Outlook

> 📝 **Guidance:** Update the [release burnup](release-burnup.md) before the review and summarize the forecast. Highlight changes since the last review.

| Item | Value |
|---|---|
| Release | R1 |
| Remaining scope | {{POINTS}} points |
| Forecast (range) | Sprint {{N+2}} to Sprint {{N+3}} |
| Risks or decisions needed | |

## 8. Action Items

| No. | Action | Owner | Due |
|---|---|---|---|
| 1 | Investigate intermittent failure in the stock stub | Tech Lead | YYYY-MM-DD |
| 2 | | | |
