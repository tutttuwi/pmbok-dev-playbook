# Project Schedule

[English](schedule.md) | [日本語](schedule.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SCH-001 |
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

## 1. Scheduling Basis

> 📝 **Guidance:** State the assumptions behind the schedule so that readers can judge its reliability. A schedule without a stated calendar, estimating method, and resource assumptions cannot be defended at a gate.

| Item | Value |
|---|---|
| Working calendar | Mon-Fri, {{HOLIDAY_CALENDAR}} |
| Estimating method | Bottom-up from the WBS dictionary / analogous / three-point |
| Schedule tool | {{TOOL}} (this Markdown file holds the baseline summary) |
| Baseline version and date | 1.0, YYYY-MM-DD (approved at G1) |
| Schedule contingency | {{DAYS}} working days, held before G5 |
| Key resource assumptions | e.g. 6 developers from month 4; test environment available from {{DATE}} |

## 2. Gantt Chart (Baseline)

> 📝 **Guidance:** Show the 13 phases, the phase gates as milestones, and mark critical-path work with `crit`. Replace the example dates. Keep detailed task scheduling in the scheduling tool; this chart is for communication.

```mermaid
gantt
    title Project schedule baseline (example)
    dateFormat YYYY-MM-DD
    axisFormat %Y-%m
    excludes weekends
    section Upstream
    01 Concept                      :crit, p01, 2027-01-04, 20d
    G0 Concept approval             :milestone, g0, after p01, 0d
    02 Requirements                 :crit, p02, after g0, 40d
    G1 Requirements baseline        :milestone, g1, after p02, 0d
    03 Basic Design                 :crit, p03, after g1, 30d
    04 Detailed Design              :crit, p04, after p03, 30d
    G2 Design baseline              :milestone, g2, after p04, 0d
    section Build
    05 Implementation               :crit, p05, after g2, 50d
    06 Unit Test                    :crit, p06, after p05, 20d
    G3 Build complete               :milestone, g3, after p06, 0d
    section Test
    07 Integration Test             :crit, p07, after g3, 20d
    08 External Integration Test    :crit, p08, after p07, 15d
    09 Performance Test             :p09, after p07, 15d
    10 Security Test                :p10, after p07, 10d
    11 System Integration Test      :crit, p11, after p08 p09 p10, 25d
    G4 Test complete                :milestone, g4, after p11, 0d
    section Release and Operations
    12 Release                      :crit, p12, after g4, 15d
    G5 Go-live                      :milestone, g5, after p12, 0d
    13 Operations hypercare         :p13, after g5, 30d
    G6 Closure                      :milestone, g6, after p13, 0d
```

## 3. Milestones and Phase Gates

| ID | Milestone | Baseline date | Forecast date | Actual date | Variance (days) | Status |
|---|---|---|---|---|---|---|
| G0 | Concept approval | YYYY-MM-DD | YYYY-MM-DD | | 0 | On track |
| G1 | Requirements baseline | YYYY-MM-DD | YYYY-MM-DD | | +3 | At risk |
| G2 | Design baseline | YYYY-MM-DD | | | | |
| G3 | Build complete | YYYY-MM-DD | | | | |
| G4 | Test complete | YYYY-MM-DD | | | | |
| G5 | Go-live | YYYY-MM-DD | | | | |
| G6 | Closure | YYYY-MM-DD | | | | |
| M-01 | Test environment ready | YYYY-MM-DD | | | | |
| M-02 | External partner test window opens | YYYY-MM-DD | | | | |

## 4. Critical Path

> 📝 **Guidance:** List the chain of activities with zero (or the lowest) total float. Any delay on this chain delays go-live. Re-check the critical path after every schedule update, because it moves.

| # | Activity | Total float (days) | Why it is critical | Owner |
|---|---|---|---|---|
| 1 | 02 Requirements sign-off by business | 0 | Business owner availability is limited | Business Owner |
| 2 | 08 External Integration Test | 0 | Partner test window is fixed by the partner | PM |
| 3 | 11 System Integration Test | 0 | Depends on 08 and on production-like environment | Test Lead |

Near-critical paths (float <= 5 days):

- 09 Performance Test: depends on production-sized test data; 4 days float.
- 10 Security Test: external assessor booking; 5 days float.

## 5. External Dependencies

| # | Dependency | Provider | Needed by | Impact if late | Linked risk |
|---|---|---|---|---|---|
| 1 | Partner API sandbox | {{PARTNER}} | Start of 08 | 08 cannot start | R-005 |
| 2 | Production infrastructure | Infrastructure team | Start of 11 | 11 runs in smaller env | R-007 |

## 6. Schedule Control Rules

> 📝 **Guidance:** Define how progress is measured and when a change request is required.

- Progress is measured weekly as percent complete by deliverable (0/50/100 rule for tasks shorter than two weeks).
- The forecast is updated weekly; the baseline is changed only through an approved [change request](change-request.md).
- Schedule Performance Index (SPI) below 0.9 for two consecutive weeks triggers a recovery plan in the [status report](status-report.md).
- Any forecast slip of a gate date is escalated to the steering committee.

## 7. Schedule Compression Options

| Option | Applicable activities | Cost / risk |
|---|---|---|
| Fast tracking | Start 07 test design during 06 | Rework if unit test finds design defects |
| Crashing | Add 2 testers to 11 | Onboarding effort, {{AMOUNT}} |
| Scope deferral | Move low-priority reports to release 2 | Requires business approval via change request |
