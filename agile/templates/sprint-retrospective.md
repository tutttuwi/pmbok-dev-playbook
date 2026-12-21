# Sprint Retrospective: Sprint {{N}}

[English](sprint-retrospective.md) | [日本語](sprint-retrospective.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-RET-{{NN}} |
| Version | 0.1 |
| Status | Draft / Final |
| Author | {{SCRUM_MASTER}} |
| Reviewers | Scrum team |
| Approver | — (team record) |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

> 📝 **Guidance:** The retrospective belongs to the Scrum team. Share only what the team agrees to share; keep individual comments anonymous. Lessons that matter beyond the team go to the [lessons learned register](../../management/templates/lessons-learned.md).

## 1. Overview

| Item | Value |
|---|---|
| Sprint | Sprint {{N}} (YYYY-MM-DD to YYYY-MM-DD) |
| Date / time | YYYY-MM-DD hh:mm–hh:mm |
| Facilitator | |
| Participants | Product Owner, Scrum Master, Developers ({{COUNT}}) |
| Sprint goal met? | Met / Partially met / Not met |
| Key facts | Velocity 23 (plan 28); 1 item not accepted; 2 escaped defects from sprint {{N-1}} |

## 2. Format

> 📝 **Guidance:** Change the format every few sprints to keep the session useful. Choose a format that fits the theme (e.g. "Sailboat" for risks, "4Ls" after a release, "Timeline" after a difficult sprint). Time box: up to 1.5 hours for a two-week sprint.

| Step | Activity | Time |
|---|---|---|
| 1. Set the stage | Check-in (one word on the sprint); safety check | 5 min |
| 2. Gather data | Review facts and previous actions; collect notes in the chosen format | 20 min |
| 3. Generate insights | Group notes, vote, discuss root causes of the top items (5 whys) | 25 min |
| 4. Decide what to do | Agree 1–3 actions with owners and done criteria | 20 min |
| 5. Close | Feedback on the retrospective itself | 5 min |

Format used this time: **Keep / Problem / Try (KPT)** / Start-Stop-Continue / Sailboat / 4Ls / Timeline / other: {{FORMAT}}

## 3. Follow-up of Previous Actions

> 📝 **Guidance:** Start with this section. Actions that were not done are discussed: drop them deliberately, or carry them over with a reason.

| ID | Action (from sprint {{N-1}}) | Owner | Status | Effect observed |
|---|---|---|---|---|
| RA-11 | Limit work in progress to 2 items per developer | Scrum Master | Done | Cycle time down from 4.1 to 3.2 days |
| RA-12 | Stabilize flaky UI tests | Developer | Done | Flaky failures 9 → 1 per sprint |
| RA-10 | Agree test windows with the carrier API partner | PM | Carried over | Partner reply pending; escalated |

## 4. Findings

> 📝 **Guidance:** Record the main points in the chosen format. Use facts and examples, not blame.

| Category | Finding | Votes |
|---|---|---|
| Keep | Pair review on `security` items found an authorization gap early | 5 |
| Problem | Stock stub is maintained by nobody; caused US-026 to miss the DoD | 7 |
| Problem | Refinement started too late; two stories had open questions on day 2 | 4 |
| Try | Assign an owner for each test stub and add contract tests | 6 |

## 5. Root Cause (Top Items)

| Finding | Root cause | Evidence |
|---|---|---|
| Stock stub unstable | Stub created ad hoc in sprint 2; no owner; not covered by contract tests | 3 stub-related failures this sprint |

## 6. Improvement Actions

> 📝 **Guidance:** Fewer, well-defined actions work better than a long list. Each action has one owner, a due date, and an observable done criterion. Put the actions in the next sprint backlog so that they get capacity.

| ID | Action | Owner | Due | Done criterion | In sprint backlog? |
|---|---|---|---|---|---|
| RA-13 | Assign stub owners and add contract tests for IF-002 stub | Tech Lead | End of sprint {{N+1}} | Contract tests run in CI; owner listed in README | Yes |
| RA-14 | Hold refinement on day 6 of each sprint (not day 9) | Product Owner | Sprint {{N+1}} | Next sprint has ≥ 1.5 sprints of ready items | Yes |

## 7. Changes to Team Agreements

| Agreement | Change | Effective from |
|---|---|---|
| Definition of Done | Example: add "test stubs updated with the interface change" to DOD-S04 | Sprint {{N+1}} |
| Working agreement | | |

## 8. Retrospective Health

| Item | Value |
|---|---|
| Retrospective rating by participants (1–5, average) | |
| Share of actions completed from the previous retrospective | 2 / 3 |
