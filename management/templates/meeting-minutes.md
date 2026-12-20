# Meeting Minutes

[English](meeting-minutes.md) | [日本語](meeting-minutes.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-MOM-{{YYYYMMDD}}-{{NN}} |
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

> 📝 **Guidance:** Distribute the draft within one working day after the meeting. Participants have two working days to request corrections; after that the minutes are considered approved. Record decisions and actions precisely; summarize discussion briefly. Do not record personal criticism.

## 1. Meeting Information

| Item | Value |
|---|---|
| Meeting | e.g. Weekly project status meeting / CCB / Steering committee / Design review |
| Date and time | YYYY-MM-DD hh:mm-hh:mm ({{TIME_ZONE}}) |
| Location / online | {{ROOM_OR_URL}} |
| Chair | {{NAME}} |
| Minute taker | {{NAME}} |
| Phase | e.g. 03 Basic Design |

## 2. Attendees

| Name | Organization / role | Attendance |
|---|---|---|
| {{NAME}} | Project Manager | Present |
| {{NAME}} | Business Owner | Present |
| {{NAME}} | Tech Lead | Present (online) |
| {{NAME}} | Security Officer | Absent (deputy: {{NAME}}) |

Distribution (not attending): {{NAMES}}

## 3. Agenda

| # | Topic | Presenter | Time (min) | Objective |
|---|---|---|---|---|
| 1 | Review of previous actions | PM | 5 | Information |
| 2 | Status and top risks | PM | 15 | Information |
| 3 | CR-007 CSV export | BO | 15 | Decision |
| 4 | Test environment delay (I-001) | Infra Lead | 15 | Decision |
| 5 | AOB | All | 5 | — |

## 4. Review of Previous Actions

| Action ID | Action | Owner | Due | Status |
|---|---|---|---|---|
| A-031 | Confirm partner sandbox date in writing | PM | YYYY-MM-DD | Done |
| A-032 | Provide production-sized test data | BO | YYYY-MM-DD | Overdue, new due YYYY-MM-DD |

## 5. Discussion Summary

> 📝 **Guidance:** One short paragraph or a few bullets per agenda item. Capture the reasoning behind decisions and any dissent.

### 5.1 Status and top risks

- Overall status Amber due to I-001. Recovery plan presented in the status report.

### 5.2 CR-007 CSV export

- Impact analysis reviewed: +5 days on non-critical path, 8 person-days from contingency.
- Security officer's deputy requested download logging; accepted as a condition.

### 5.3 Test environment delay (I-001)

- Infrastructure team can provide the database server by YYYY-MM-DD if the purchase approval is accelerated.

## 6. Decisions

| Decision ID | Decision | Decided by | Related item |
|---|---|---|---|
| D-015 | CR-007 approved with the condition that downloads are logged | CCB | CR-007 |
| D-016 | IT Head to fast-track purchase approval for the integration test DB server | IT Head | I-001 |

## 7. Action Items

| Action ID | Action | Owner | Due | Related item |
|---|---|---|---|---|
| A-033 | Update RTM and screen spec SCR-012 for CR-007 | Architect | YYYY-MM-DD | CR-007 |
| A-034 | Submit purchase approval for DB server | Infra Lead | YYYY-MM-DD | I-001 |
| A-035 | Update risk register with R-021 (export performance) | PM | YYYY-MM-DD | CR-007 |

## 8. Registers Updated After This Meeting

- [ ] [Issue log](issue-log.md)
- [ ] [Risk register](risk-register.md)
- [ ] [Change request](change-request.md) decision recorded
- [ ] [Status report](status-report.md) next issue

## 9. Next Meeting

| Item | Value |
|---|---|
| Date and time | YYYY-MM-DD hh:mm |
| Planned topics | {{TOPICS}} |
