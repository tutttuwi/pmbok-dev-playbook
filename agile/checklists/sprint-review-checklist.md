# Sprint Review Checklist (Agile)

[English](sprint-review-checklist.md) | [日本語](sprint-review-checklist.ja.md)

Use this checklist to review how well each sprint follows the agreed Scrum practices and quality rules. The Scrum Master and Product Owner go through it before the sprint review and the retrospective; QA, security, and operations leads join for the release readiness category. Apply only the categories relevant to the sprint, and use the findings as input to the retrospective. See the [agile edition](../README.md), the [Definition of Ready](../templates/definition-of-ready.md), and the [Definition of Done](../templates/definition-of-done.md).

- Priority: `Must` = an NG needs an action in the next sprint; `Should` = an NG is discussed at the retrospective.
- Result: `OK`, `NG`, or `N/A`.

## 1. Backlog Refinement and Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| AGL-01 | Stories at the top of the product backlog are written with a clear user, need, and benefit, and open questions are resolved. | Must | | |
| AGL-02 | Acceptance criteria are in Given/When/Then form, testable, and include at least one error or alternative flow; test data needs are known. | Must | | |
| AGL-03 | Each story traces to a requirement ID or product goal, and the traceability matrix is kept current. | Must | | |
| AGL-04 | Non-functional tags (`perf`, `security`, `a11y`, `ops`, `data`) are set and backed by acceptance criteria. | Must | | |
| AGL-05 | Stories are estimated by the Developers and small enough to finish within one sprint. | Must | | |
| AGL-06 | Dependencies on other teams, external systems, environments, and interface specifications are identified with dates. | Must | | |
| AGL-07 | At least 1.5 sprints of ready items are available at the top of the backlog. | Should | | |
| AGL-08 | Risks, spikes, technical debt, and postmortem actions are visible in the product backlog, not in side lists. | Should | | |

## 2. Sprint Planning

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| AGL-09 | The sprint goal is one clear statement of value, agreed by the Product Owner and the Developers. | Must | | |
| AGL-10 | The forecast is based on capacity (absences, support duty) and recent velocity, not on a target. | Must | | |
| AGL-11 | Every selected item meets the Definition of Ready, or is a time-boxed spike agreed by the Product Owner. | Must | | |
| AGL-12 | At least one improvement action from the previous retrospective is in the sprint backlog. | Should | | |
| AGL-13 | Sprint risks and dependencies are listed with owners; risks with wider impact are added to the risk register. | Should | | |

## 3. During the Sprint

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| AGL-14 | Every change is merged through a reviewed pull request; no direct commits to main. | Must | | |
| AGL-15 | Security-tagged changes are reviewed by a security-aware reviewer, and the threat model is updated where needed. | Must | | |
| AGL-16 | CI runs build, unit and integration tests, coverage, SAST, SCA, and secret scanning on every pull request, and main stays green. | Must | | |
| AGL-17 | New Critical/High findings from SAST or SCA are fixed within the sprint or accepted with a documented reason and expiry. | Must | | |
| AGL-18 | Unit and integration tests are written with the code; coverage of changed code meets the target. | Must | | |
| AGL-19 | Performance smoke tests for key scenarios run in the pipeline and stay within budget. | Should | | |
| AGL-20 | The increment is deployed to the shared test environment automatically and at least daily. | Should | | |
| AGL-21 | Defects found in the sprint are fixed in the sprint or recorded in the backlog with severity. | Must | | |
| AGL-22 | Impediments raised at the daily scrum are tracked and resolved or escalated within two days. | Should | | |
| AGL-23 | Work in progress is limited; items are finished before new ones are started. | Should | | |
| AGL-24 | Design notes, API specifications, and runbooks are updated together with the code. | Should | | |

## 4. Sprint Review

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| AGL-25 | Only items that meet the Definition of Done are presented as done; others are returned to the backlog with a reason. | Must | | |
| AGL-26 | The increment is demonstrated on an integrated environment, not on a developer's machine. | Must | | |
| AGL-27 | Sprint-level DoD items (regression suite, performance smoke, no Severity 1/2 defects, dependency vulnerabilities) are confirmed with evidence. | Must | | |
| AGL-28 | Achievement of the sprint goal is stated explicitly, with the reason if not met. | Must | | |
| AGL-29 | The right stakeholders (business users, Product Owner, and others affected) attended and gave feedback. | Should | | |
| AGL-30 | All feedback is recorded with a decision (new item, refined item, rejected) and reflected in the product backlog. | Must | | |
| AGL-31 | The release burnup and forecast range are updated and shown, including scope changes. | Should | | |
| AGL-32 | Changes to the release goal, budget, or contract scope are raised through change control, not decided in the review. | Must | | |

## 5. Retrospective

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| AGL-33 | Previous improvement actions are reviewed first, with their status and observed effect. | Must | | |
| AGL-34 | Findings are based on facts (metrics, examples), and the session is blame-free. | Should | | |
| AGL-35 | Root causes of the top issues are analyzed before actions are chosen. | Should | | |
| AGL-36 | One to three actions are agreed, each with one owner, a due date, and a done criterion. | Must | | |
| AGL-37 | Changes to the DoR, DoD, or working agreements are recorded in those documents with a version. | Should | | |
| AGL-38 | Lessons useful beyond the team are submitted to the lessons learned register. | Should | | |

## 6. Release Readiness (When the Increment Is Released)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| AGL-39 | The release goal is met, or the Product Owner has explicitly accepted the reduced scope. | Must | | |
| AGL-40 | External integration tests with partner systems are complete for the release scope. | Must | | |
| AGL-41 | Load and stress tests in a production-like environment meet the non-functional requirements. | Must | | |
| AGL-42 | A vulnerability assessment of the release candidate shows no open Critical/High findings, or residual risks are formally accepted. | Must | | |
| AGL-43 | System integration test and user acceptance are complete and signed off by the business owner. | Must | | |
| AGL-44 | The release candidate is the same artifact that was tested (version and hash identified). | Must | | |
| AGL-45 | The runbook and rollback procedure are rehearsed, and the operations team has accepted the handover. | Must | | |
| AGL-46 | Release notes and user communication are ready; open known issues have workarounds. | Should | | |
| AGL-47 | The go-live checklist is completed and the release decision (gate G5) is recorded. | Must | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers | |
| Scope (sprint number, release) | |
| Categories applied | 1 / 2 / 3 / 4 / 5 / 6 |
| Findings by severity — Critical / High / Medium / Low | 0 / 0 / 0 / 0 |
| Decision | OK / OK with actions / Actions required before release |
| Follow-up items (retrospective action IDs) | |
