# System Test Report

[English](system-test-report.md) | [日本語](system-test-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SIT-003 |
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

> 📝 **Guidance:** Write for the steering committee. State in a few lines whether exit criteria are met, the quality of the system, the main residual risks, and the recommendation for UAT and release. Decisions requested from the committee must be explicit.

| Item | Value |
|---|---|
| Target | {{SYSTEM_NAME}} release {{RELEASE}}, final build {{BUILD_ID}} |
| Test period | YYYY-MM-DD to YYYY-MM-DD |
| Exit criteria | Met / Met with conditions / Not met |
| Recommendation | Proceed to UAT / Proceed with conditions / Extend SIT |
| Decisions requested | e.g. "Accept workaround for SIT-D-118 until release 1.0.1" |

## 2. Execution Results

### 2.1 Results by area

| Area | Planned | Executed | Passed | Failed | Blocked | Not run | Pass rate |
|---|---|---|---|---|---|---|---|
| Order to cash | 45 | 45 | 44 | 1 | 0 | 0 | 97.8% |
| Procure to pay | 30 | 30 | 30 | 0 | 0 | 0 | 100% |
| Closing | 20 | 20 | 20 | 0 | 0 | 0 | 100% |
| Non-functional | 19 | 19 | 18 | 1 | 0 | 0 | 94.7% |
| Operations procedures | 15 | 15 | 15 | 0 | 0 | 0 | 100% |
| Migration | 12 | 12 | 12 | 0 | 0 | 0 | 100% |
| **Total** | **141** | **141** | **139** | **2** | **0** | **0** | **98.6%** |

### 2.2 Progress trend

> 📝 **Guidance:** Show cumulative planned, executed, and passed scenarios per week (or per day for short tests). Explain any period where the lines diverged and what was done.

```mermaid
xychart-beta
    title "Cumulative scenarios (planned / executed / passed)"
    x-axis ["W1", "W2", "W3", "W4", "W5", "W6"]
    y-axis "Scenarios" 0 --> 150
    line [20, 50, 80, 110, 130, 141]
    line [18, 42, 70, 104, 128, 141]
    line [15, 36, 62, 96, 124, 139]
```

| Period | Observation | Action taken |
|---|---|---|
| W2 | Executed fell behind plan by 8 scenarios | External system A test environment down for 2 days; switched order of scenarios |

## 3. Defects

### 3.1 Defects by severity and status

| Severity | Found | Closed | Open | Open with approved workaround |
|---|---|---|---|---|
| Critical | 2 | 2 | 0 | 0 |
| High | 11 | 10 | 1 | 1 |
| Medium | 38 | 31 | 7 | — |
| Low | 25 | 14 | 11 | — |

### 3.2 Defect arrival and closure

```mermaid
xychart-beta
    title "New vs closed defects per week"
    x-axis ["W1", "W2", "W3", "W4", "W5", "W6"]
    y-axis "Defects" 0 --> 30
    bar [12, 24, 18, 10, 6, 6]
    line [3, 10, 14, 12, 9, 9]
```

> Bars: new defects. Line: closed defects. The trend converged from W4.

### 3.3 Open defects at exit

| Defect ID | Severity | Summary | Workaround | Planned fix | Business owner approval |
|---|---|---|---|---|---|
| SIT-D-118 | High | Credit note not generated for partial returns over 3 lines | Manual credit note by accounting | Release 1.0.1 | Approved YYYY-MM-DD |

### 3.4 Defect analysis

> 📝 **Guidance:** Analyze root cause categories (requirements, design, coding, environment, data, test) and injection phase. Recommend process improvements for the remaining phases or the next project.

| Root cause | Count | Share | Observation |
|---|---|---|---|
| Requirements ambiguity | 14 | 18% | Month-end rules for partial shipments unclear |
| Design | 9 | 12% | |
| Coding | 32 | 42% | |
| Migration data | 12 | 16% | Legacy code values not mapped |
| Environment / test | 9 | 12% | |

## 4. Non-Functional and Operational Results

| Item | Target | Measured | Result | Evidence |
|---|---|---|---|---|
| DB failover RTO | ≤ 5 min | 2 min 40 s | Pass | EV-NF-003 |
| DB failover RPO | 0 | 0 | Pass | EV-NF-003 |
| Full restore time | ≤ 4 h | 3 h 10 min | Pass | EV-NF-011 |
| Nightly batch window | 01:00-05:00 | 01:00-04:20 | Pass | EV-NF-015 |
| Month-end batch window | 01:00-06:00 | 01:00-06:25 | Fail, tuned and retested: 05:40 | EV-NF-016 |
| Runbook steps corrected | — | 23 corrections in 15 runbooks | Done | OPS-RB change log |

## 5. Data Migration Verification

| Check | Result |
|---|---|
| Record count reconciliation (all tables) | Match |
| Amount reconciliation (receivables, inventory value) | Difference 0 |
| Business transactions on migrated data | 12 / 12 scenarios passed |
| Elapsed migration time in rehearsal | 9 h 30 min (cutover window 12 h) |

## 6. Requirements Coverage

| Requirement type | Total | Verified | Deviation approved | Not verified |
|---|---|---|---|---|
| Functional | 182 | 180 | 2 | 0 |
| Non-functional | 46 | 45 | 1 | 0 |

## 7. Exit Criteria Assessment

| Criterion | Threshold | Actual | Met |
|---|---|---|---|
| Execution rate | 100% | 100% | Yes |
| Pass rate | ≥ 98% | 98.6% | Yes |
| Open Critical | 0 | 0 | Yes |
| Open High | 0 or approved workaround | 1 with approved workaround | Yes |
| Open Medium | ≤ 10 | 7 | Yes |
| Defect trend | Converging 5 days | Converging | Yes |
| Non-functional targets | All met | All met after tuning | Yes |

## 8. UAT Readiness

| Condition | Status |
|---|---|
| Critical / High defects in UAT scope closed or workaround approved | Yes |
| UAT environment and migrated data ready | Yes |
| Known issues list shared with UAT participants | Yes |
| UAT participants trained and scheduled | Yes |

## 9. Residual Risks and Recommendations

| Risk / recommendation | Owner | Due |
|---|---|---|
| Month-end batch margin is only 20 min; monitor in first 3 closings and prepare tuning plan | Tech lead | YYYY-MM-DD |

## 10. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| Test lead | | YYYY-MM-DD | |
| Business owner | | YYYY-MM-DD | |
| PM | | YYYY-MM-DD | |
