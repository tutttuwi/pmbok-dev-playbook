# System Integration Test Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the [system test plan](../templates/system-test-plan.md), the [system test scenarios](../templates/system-test-scenario.md), and the [system test report](../templates/system-test-report.md). Follow the [review process](../../../docs/review-process.md).

## 1. Completeness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-01 | Every in-scope business area has end-to-end scenarios covering the main flow and key alternative and exception flows. | Must | | |
| SIT-02 | Calendar-driven processing (month-end, fiscal year-end, holidays, leap year) is covered with a planned sequence of system dates. | Must | | |
| SIT-03 | Non-functional scenarios cover availability / failover, backup and restore, and batch window with measurable targets. | Must | | |
| SIT-04 | Operations procedures (start / stop, job rerun, alert response, account administration) are tested by the operations team using the actual runbooks. | Must | | |
| SIT-05 | Data migration verification includes count reconciliation, amount reconciliation, and business transactions on migrated data. | Must | | |
| SIT-06 | Items out of scope for SIT are listed with the phase or activity that covers them. | Must | | |
| SIT-07 | Interactions with every external system are exercised in at least one end-to-end scenario. | Must | | |

## 2. Correctness and Testability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-08 | Each scenario has specific expected results (values, statuses, counts), not "works correctly". | Must | | |
| SIT-09 | Data checkpoints are defined at each hand-off between subsystems and external systems. | Must | | |
| SIT-10 | Preconditions, test users, system date, and test data are specified for each scenario. | Must | | |
| SIT-11 | Non-functional targets (RTO, RPO, batch end time) match the approved non-functional requirements. | Must | | |
| SIT-12 | Failure injection steps for failover tests follow an approved runbook and include a recovery step. | Must | | |
| SIT-13 | Backup tests include an actual restore and data verification, not only backup job success. | Must | | |

## 3. Traceability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-14 | Every scenario references the requirement IDs it verifies. | Must | | |
| SIT-15 | Every functional and non-functional requirement is covered by at least one scenario or has an approved deviation. | Must | | |
| SIT-16 | The requirements traceability matrix is updated with SIT results. | Must | | |
| SIT-17 | Defects reference the scenario ID and the build in which they were found and fixed. | Should | | |

## 4. Environment and Data

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-18 | Differences between the SIT environment and production are listed with their impact on result validity. | Must | | |
| SIT-19 | Redundancy in the SIT environment is sufficient to execute failover tests meaningfully. | Must | | |
| SIT-20 | Stubs used for external systems are approved, and the scenarios they cannot cover are listed. | Must | | |
| SIT-21 | Test data uses migrated data from the latest rehearsal, with personal data masked. | Must | | |
| SIT-22 | Data volume is production-scale for batch window and migration tests. | Should | | |
| SIT-23 | Build deployment rules (timing, smoke test, regression set) are defined to keep the environment stable. | Should | | |

## 5. Planning and Progress Control

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-24 | Entry, suspension, resumption, and exit criteria are defined with numeric thresholds. | Must | | |
| SIT-25 | Exit criteria include defect thresholds by severity and a defect convergence condition. | Must | | |
| SIT-26 | Progress is tracked daily as planned vs executed vs passed, with blocked and not-run counts visible. | Must | | |
| SIT-27 | Deviations in the progress trend are explained with the corrective action taken. | Should | | |
| SIT-28 | Business users participate in scenario review and result confirmation. | Must | | |
| SIT-29 | Dependencies on external parties (test environment windows, data provision) are agreed and scheduled. | Should | | |

## 6. Results and Exit Decision

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-30 | All planned scenarios are executed, or the omission is approved with risk assessment. | Must | | |
| SIT-31 | There are zero open Critical defects. | Must | | |
| SIT-32 | Each open High defect has a workaround approved by the business owner and a scheduled fix. | Must | | |
| SIT-33 | Open Medium defects are within the agreed limit, each with a fix plan. | Must | | |
| SIT-34 | Non-functional results are recorded as measured values with evidence and compared with targets. | Must | | |
| SIT-35 | Migration rehearsal elapsed time fits within the cutover window with margin. | Must | | |
| SIT-36 | Defect root cause analysis is performed and improvement actions are assigned. | Should | | |
| SIT-37 | Runbook corrections found during testing are reflected and handed over to operations. | Must | | |

## 7. UAT Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SIT-38 | UAT readiness conditions are defined and each is assessed with evidence. | Must | | |
| SIT-39 | The UAT environment and data are prepared and verified before UAT starts. | Must | | |
| SIT-40 | A known issues and workarounds list is shared with UAT participants. | Must | | |
| SIT-41 | UAT participants are trained and their availability is confirmed. | Should | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers | |
| Documents reviewed (ID / version) | |
| Defects found (Critical / High / Medium / Low) | 0 / 0 / 0 / 0 |
| Decision | Approved / Approved with conditions / Rework required |
| Conditions / follow-up actions | |
