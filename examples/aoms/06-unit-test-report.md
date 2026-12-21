# Unit Test Report: AOMS — Aozora Online Order Management System

[English](06-unit-test-report.md) | [日本語](06-unit-test-report.ja.md)

> Filled-in example for the fictional AOMS project. Template: [unit-test-report.md](../../phases/06-unit-test/templates/unit-test-report.md).

| Item | Value |
|---|---|
| Document ID | AOMS-UT-003 |
| Version | 1.0 |
| Status | Approved |
| Author | Kobayashi (QA lead) |
| Reviewers | Watanabe (Architect / Tech lead), Mirai Systems development lead |
| Approver | Takahashi (PM) |
| Last updated | 2027-09-22 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-09-17 | Kobayashi | Initial draft after sprint 8 test run |
| 0.9 | 2027-09-20 | Kobayashi | Added quality evaluation of module COM after assertion review |
| 1.0 | 2027-09-22 | Kobayashi | Approved for gate G3 (2027-09-24) |

## 1. Summary

Unit testing of AOMS release 1.0 (about 85 KLOC of TypeScript and Kotlin, 420 unit-test classes) ran in sprints 1–8. All 5,900 test cases were executed; 5,899 passed. 264 defects were found and 263 are closed. The scope is **ready for gate G3 and external integration test with one condition**: the integration adapters (INT) are 2 points below the branch-coverage target and one Medium defect is open. Both are due before the external integration test starts on 2027-09-27.

| Item | Value |
|---|---|
| Test period | 2027-06-07 to 2027-09-22 (sprints 1–8) |
| Scope | All modules of AOMS release 1.0: ORD, STK, ADM, INT, COM |
| Plan reference | AOMS-UT-001 |
| Conclusion | Ready for integration test with one condition (see §7) |
| Build / commit tested | `release/1.0` at commit `4f9c2e1` (CI run #1873) |

## 2. Test Execution Results

Module key: ORD = ordering (FR-ORD-001 to 004), STK = stock and shipment (FR-STK-001, FR-SHP-001), ADM = sales-admin and user admin (FR-ADM-001, FR-USR-001), INT = integration adapters (ERP, carrier, e-mail), COM = common, authentication, and front-end shell.

| Module | Size (KLOC) | Planned cases | Executed | Passed | Failed | Blocked | Pass rate |
|---|---|---|---|---|---|---|---|
| ORD | 24.0 | 1,850 | 1,850 | 1,850 | 0 | 0 | 100% |
| STK | 11.5 | 780 | 780 | 780 | 0 | 0 | 100% |
| ADM | 13.0 | 860 | 860 | 860 | 0 | 0 | 100% |
| INT | 12.5 | 1,020 | 1,020 | 1,019 | 1 | 0 | 99.9% |
| COM | 24.0 | 1,390 | 1,390 | 1,390 | 0 | 0 | 100% |
| **Total** | **85.0** | **5,900** | **5,900** | **5,899** | **1** | **0** | **99.98%** |

## 3. Coverage Results

| Module | Risk | Statement (C0) | Branch (C1) | Target C0 / C1 | Judgment |
|---|---|---|---|---|---|
| ORD | High | 94% | 90% | 90% / 85% | Met |
| STK | Medium | 88% | 81% | 85% / 75% | Met |
| ADM | Medium | 87% | 79% | 85% / 75% | Met |
| INT | High | 91% | 83% | 90% / 85% | **Not met** (C1) |
| COM | Medium | 86% | 77% | 85% / 75% | Met |

Coverage exclusions: generated OpenAPI clients (`/generated/**`), database migration scripts, and configuration classes. Reason: no business logic; covered by contract and integration tests.

## 4. Defect Results

### 4.1 Defect Counts and Density

Test density target range: 50–100 cases/KLOC.

| Module | Defects (total) | Critical | High | Medium | Low | Defect density (/KLOC) | Target range | Test density (cases/KLOC) |
|---|---|---|---|---|---|---|---|---|
| ORD | 98 | 0 | 9 | 47 | 42 | 4.1 | 2-8 | 77 |
| STK | 31 | 0 | 2 | 14 | 15 | 2.7 | 2-8 | 68 |
| ADM | 36 | 0 | 3 | 17 | 16 | 2.8 | 2-8 | 66 |
| INT | 58 | 1 | 7 | 28 | 22 | 4.6 | 2-8 | 82 |
| COM | 41 | 0 | 2 | 19 | 20 | 1.7 | 2-8 | 58 |
| **Total** | **264** | **1** | **23** | **125** | **115** | **3.1** | 2-8 | **69** |

### 4.2 Defects by Cause

```mermaid
pie showData
    title Defects by cause (264)
    "Coding error" : 151
    "Design omission or ambiguity" : 58
    "Specification misunderstanding" : 33
    "Test error" : 22
```

### 4.3 Defect Convergence

| Sprint | New defects | Cumulative | Closed | Open |
|---|---|---|---|---|
| S1 | 18 | 18 | 12 | 6 |
| S2 | 31 | 49 | 27 | 10 |
| S3 | 42 | 91 | 38 | 14 |
| S4 | 47 | 138 | 45 | 16 |
| S5 | 44 | 182 | 46 | 14 |
| S6 | 38 | 220 | 40 | 12 |
| S7 | 28 | 248 | 33 | 7 |
| S8 | 16 | 264 | 22 | 1 |

New defects per sprint peaked in S4 (47) and fell to 16 in S8, while closures exceeded arrivals from S5. The trend is converging.

## 5. Quality Evaluation

| Test density \ Defect density | Below range | Within range | Above range |
|---|---|---|---|
| **Above range** | Good quality, or redundant tests — check | Good | Quality issue — investigate design and code |
| **Within range** | Possibly weak tests — check assertions | **Good (expected)** | Quality issue — additional review |
| **Below range** | Insufficient testing — add tests | Insufficient testing — add tests | Serious — stop and analyze |

| Module | Position in matrix | Evaluation and action |
|---|---|---|
| ORD | Within / within | Good. 6 of the 9 High defects were cut-off boundary errors (14:59:59 / 15:00:00, later 17:00 after CR-003). A decision table for cut-off rules was added to the detailed design and all time-boundary tests were re-derived from it. |
| STK | Within / within | Good. |
| ADM | Within / within | Good. |
| INT | Within / within | Good. The Critical defect (ERP order message sent twice after a consumer restart) was found by the ERP contract tests built as the R-01 mitigation. |
| COM | Within / below | Low defect density with the lowest test density. Assertion review of 120 cases: 14 tests strengthened, 3 additional defects found (counted). Judged acceptable. |

## 6. Open Defects and Deviations

| Defect ID | Module | Severity | Summary | Plan | Due date |
|---|---|---|---|---|---|
| AOMS-DEF-0218 | INT | Medium | ERP rejection code `E-212` (credit hold) mapped to a generic error message instead of "Order on credit hold — contact sales admin" | Fix and add test before external integration test | 2027-09-24 |

## 7. Conclusion and Conditions

| Item | Value |
|---|---|
| Exit criteria met | Yes, except INT C1 coverage (83% vs 85%) |
| Conditions | Add branch tests for carrier retry and ERP error mapping in INT, and fix AOMS-DEF-0218, by 2027-09-24 (verified at G3) |
| Residual risks | ERP and carrier behavior is verified only against mocks; covered in external integration test (phase 08) |
| Recommendation | Pass gate G3; proceed to external integration test from 2027-09-27 |

## 8. Lessons Learned

- ERP contract tests built on the interface mock (R-01 mitigation) found 23 mapping defects before any real connection. Keep mock-based contract tests for every new interface.
- Time-boundary defects concentrated in cut-off control. Use a decision table and an injectable clock for every time-dependent rule.
- Unit tests did not count SQL statements per request. Consider query-count assertions for list APIs (an N+1 query was later found in the performance test).

## 9. Attachments

- CI test result report: CI run #1873 (internal CI server)
- Coverage report: coverage dashboard, `release/1.0` at `4f9c2e1`
- Defect list (issue tracker query): `project = AOMS AND phase = UT`
