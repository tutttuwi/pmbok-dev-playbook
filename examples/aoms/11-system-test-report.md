# System Test Report: AOMS

[English](11-system-test-report.md) | [日本語](11-system-test-report.ja.md)

> Filled-in example for the fictional AOMS project. Template: [system-test-report.md](../../phases/11-system-integration-test/templates/system-test-report.md).

| Item | Value |
|---|---|
| Document ID | AOMS-SIT-003 |
| Version | 1.0 |
| Status | Approved |
| Author | Kobayashi (QA lead) |
| Reviewers | Watanabe (Architect / Tech lead), Yamamoto (Ops lead), Nakamura (Security lead) |
| Approver | Takahashi (PM) |
| Last updated | 2027-12-10 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-12-06 | Kobayashi | Initial draft with results up to W5 |
| 0.9 | 2027-12-09 | Kobayashi | Final W6 results and exit criteria assessment |
| 1.0 | 2027-12-10 | Kobayashi | Approved; workarounds for SIT-D-061 and SIT-D-070 approved by business owner |

## 1. Summary

System integration test ran for six weeks on the production-equivalent staging environment with the ERP test environment, the carrier sandbox, and the e-mail service connected. All 141 scenarios were executed and 139 passed. The 2 failed scenarios are deferred to release 1.0.2 with approved workarounds. 76 defects were found; there are no open Critical or High defects, and the arrival trend has converged since W4. **Exit criteria are met with conditions. Recommendation: proceed to UAT (2027-12-13 to 2027-12-16) and to gate G4 on 2027-12-17.**

| Item | Value |
|---|---|
| Target | AOMS release 1.0, final build v1.0.0-rc.6 |
| Test period | 2027-11-01 to 2027-12-10 (W1–W6) |
| Exit criteria | Met with conditions |
| Recommendation | Proceed with conditions |
| Decisions requested | Accept the workarounds for SIT-D-061 and SIT-D-070 until release 1.0.2 (planned 2028-02-08) |

## 2. Execution Results

### 2.1 Results by area

| Area | Planned | Executed | Passed | Failed | Blocked | Not run | Pass rate |
|---|---|---|---|---|---|---|---|
| Ordering (UC-01, UC-02, FR-ORD-001 to 004) | 44 | 44 | 43 | 1 | 0 | 0 | 97.7% |
| Stock and shipment (UC-03, FR-STK-001, FR-SHP-001) | 20 | 20 | 20 | 0 | 0 | 0 | 100% |
| Sales-admin and user admin (FR-ADM-001, FR-USR-001) | 22 | 22 | 22 | 0 | 0 | 0 | 100% |
| End-to-end integration (ERP, carrier, e-mail) | 18 | 18 | 18 | 0 | 0 | 0 | 100% |
| Non-functional (availability, recovery, accessibility, security regression) | 17 | 17 | 16 | 1 | 0 | 0 | 94.1% |
| Operations procedures | 12 | 12 | 12 | 0 | 0 | 0 | 100% |
| Initial data load (customer, user, product masters) | 8 | 8 | 8 | 0 | 0 | 0 | 100% |
| **Total** | **141** | **141** | **139** | **2** | **0** | **0** | **98.6%** |

### 2.2 Progress trend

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
| W2 | Executed fell behind plan by 8 scenarios | Carrier sandbox unavailable for 2 days (2027-11-09 and 11-10); scenarios without IF-003 were brought forward |
| W4 | Passed fell behind executed by 8 scenarios | Two High defects in order change after ERP acceptance (SIT-D-052, SIT-D-058); fixed and re-tested in W5 |

## 3. Defects

### 3.1 Defects by severity and status

| Severity | Found | Closed | Open | Open with approved workaround |
|---|---|---|---|---|
| Critical | 1 | 1 | 0 | 0 |
| High | 9 | 9 | 0 | 0 |
| Medium | 38 | 33 | 5 | 2 |
| Low | 28 | 16 | 12 | — |
| **Total** | **76** | **59** | **17** | **2** |

### 3.2 Defect arrival and closure

```mermaid
xychart-beta
    title "New vs closed defects per week"
    x-axis ["W1", "W2", "W3", "W4", "W5", "W6"]
    y-axis "Defects" 0 --> 30
    bar [12, 24, 18, 10, 6, 6]
    line [3, 10, 14, 13, 10, 9]
```

Bars: new defects (total 76). Line: closed defects (total 59). Closures have exceeded arrivals since W4; open defects fell from 27 (W3) to 17 (W6).

### 3.3 Open defects at exit

(Excerpt: the 2 defects behind the failed scenarios. The other 3 Medium and 12 Low open defects are in the known issues list KI v1.2.)

| Defect ID | Severity | Summary | Workaround | Planned fix | Business owner approval |
|---|---|---|---|---|---|
| SIT-D-061 | Medium | Favorites list with more than 200 items is not sorted by last order date (FR-ORD-002) | Use the search box or the "recent orders" tab | Release 1.0.2 | Approved 2027-12-10 |
| SIT-D-070 | Medium | Focus indicator of the delivery date picker has 2.4:1 contrast; WCAG 2.2 SC 1.4.11 requires 3:1 | The date can be typed into the field; screen reader labels are correct | Release 1.0.2 | Approved 2027-12-10 |

### 3.4 Defect analysis

| Root cause | Count | Share | Observation |
|---|---|---|---|
| Requirements ambiguity | 10 | 13.2% | Rules for changing an order after ERP acceptance were not specified |
| Design | 12 | 15.8% | |
| Coding | 34 | 44.7% | |
| Master data / initial load | 8 | 10.5% | ERP customer master contains closed branches still flagged as active |
| Environment / test | 12 | 15.8% | Carrier sandbox outage; expired test user data |

## 4. Non-Functional and Operational Results

| Item | Target | Measured | Result | Evidence |
|---|---|---|---|---|
| API pod failure (1 of 3 pods stopped) | No user-visible error | 0 errors; replacement ready in 40 s | Pass | EV-NF-002 |
| DB failover RTO | ≤ 4 h (NFR RTO) | 1 min 50 s | Pass | EV-NF-003 |
| Point-in-time restore RPO | ≤ 15 min | 5 min | Pass | EV-NF-004 |
| Full restore time | ≤ 4 h | 1 h 20 min | Pass | EV-NF-011 |
| Customer master batch (IF-004) | Finish by 06:00 | 05:00–05:17 | Pass | EV-NF-015 |
| Accessibility, customer screens | WCAG 2.2 AA, 0 failures | 1 failure (SIT-D-070) | Fail, deviation approved | EV-NF-018 |
| Runbook steps corrected | — | 17 corrections in 11 runbooks | Done | OPS-RB change log |

## 5. Data Migration Verification

AOMS is a new system; "migration" is the initial load of masters from the ERP.

| Check | Result |
|---|---|
| Record count reconciliation (812 customer companies, 3,140 ship-to addresses, 2,410 user accounts, 11,860 products) | Match |
| Customer-specific price reconciliation (all price lists) | Difference 0 |
| Business transactions on loaded data | 8 / 8 scenarios passed |
| Elapsed load time in rehearsal | 58 min (cutover slot 60 min) |

## 6. Requirements Coverage

| Requirement type | Total | Verified | Deviation approved | Not verified |
|---|---|---|---|---|
| Functional | 58 | 57 | 1 (FR-ORD-002, SIT-D-061) | 0 |
| Non-functional | 32 | 31 | 1 (accessibility, SIT-D-070) | 0 |

## 7. Exit Criteria Assessment

| Criterion | Threshold | Actual | Met |
|---|---|---|---|
| Execution rate | 100% | 100% | Yes |
| Pass rate | ≥ 98% | 98.6% | Yes |
| Open Critical | 0 | 0 | Yes |
| Open High | 0 or approved workaround | 0 | Yes |
| Open Medium | ≤ 10 | 5 (2 with approved workaround) | Yes |
| Defect trend | Converging 5 days | Converging since W4 | Yes |
| Non-functional targets | All met | All met except WCAG item (deviation approved) | Yes, with condition |

## 8. UAT Readiness

| Condition | Status |
|---|---|
| Critical / High defects in UAT scope closed or workaround approved | Yes |
| UAT environment and loaded master data ready | Yes |
| Known issues list shared with UAT participants | Yes (KI v1.2) |
| UAT participants trained and scheduled | Yes: 6 sales-admin key users and 3 pilot customer companies, 2027-12-13 to 12-16 |

## 9. Residual Risks and Recommendations

| Risk / recommendation | Owner | Due |
|---|---|---|
| Real ERP behavior at month-end not yet observed (PR-01); monitor IF-001 lag at the first month-end after go-live | Watanabe | 2028-02-03 |
| Fix the 17 open defects (5 Medium, 12 Low) in release 1.0.2 | Watanabe | 2028-02-08 |
| Rehearse cutover and rollback twice (2027-12-04 done, 2027-12-18 planned) | Yamamoto | 2027-12-18 |

## 10. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| Test lead | Kobayashi | 2027-12-10 | Approved |
| Business owner | Ito | 2027-12-10 | Approved with workarounds for SIT-D-061 and SIT-D-070 |
| PM | Takahashi | 2027-12-10 | Approved |
