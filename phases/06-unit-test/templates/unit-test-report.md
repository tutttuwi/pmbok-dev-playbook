# Unit Test Report: {{SYSTEM_NAME}}

[English](unit-test-report.md) | [日本語](unit-test-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-UT-003 |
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

> 📝 **Guidance:** Write the conclusion first in 3-5 lines: is the scope ready for integration test, what are the residual risks, and which conditions apply. Decision makers may read only this section.

| Item | Value |
|---|---|
| Test period | YYYY-MM-DD to YYYY-MM-DD |
| Scope | Order, Payment, Inventory modules (release {{RELEASE}}) |
| Plan reference | {{PROJECT}}-UT-001 |
| Conclusion | Ready for integration test with one condition (see §7) |
| Build / commit tested | `{{COMMIT_HASH}}` |

## 2. Test Execution Results

| Module | Size (KLOC) | Planned cases | Executed | Passed | Failed | Blocked | Pass rate |
|---|---|---|---|---|---|---|---|
| Order | 4.2 | 320 | 320 | 320 | 0 | 0 | 100% |
| Payment | 2.1 | 180 | 180 | 179 | 1 | 0 | 99.4% |
| Inventory | 1.8 | 150 | 150 | 150 | 0 | 0 | 100% |
| **Total** | **8.1** | **650** | **650** | **649** | **1** | **0** | **99.8%** |

## 3. Coverage Results

| Module | Risk | Statement (C0) | Branch (C1) | Target C0 / C1 | Judgment |
|---|---|---|---|---|---|
| Order | High | 96% | 91% | 95% / 90% | Met |
| Payment | High | 95% | 88% | 95% / 90% | **Not met** (C1) |
| Inventory | Medium | 92% | 83% | 90% / 80% | Met |

Coverage exclusions: generated API clients (`/generated/**`), configuration classes. Reason: no business logic.

## 4. Defect Results

### 4.1 Defect Counts and Density

| Module | Defects (total) | Critical | High | Medium | Low | Defect density (/KLOC) | Target range | Test density (cases/KLOC) |
|---|---|---|---|---|---|---|---|---|
| Order | 21 | 0 | 3 | 10 | 8 | 5.0 | 2-8 | 76 |
| Payment | 4 | 0 | 1 | 2 | 1 | 1.9 | 2-8 | 86 |
| Inventory | 9 | 0 | 0 | 5 | 4 | 5.0 | 2-8 | 83 |
| **Total** | **34** | **0** | **4** | **17** | **13** | **4.2** | 2-8 | **80** |

> 📝 **Guidance:** Target ranges are examples; use your organization's baseline. Always compare density with test density before judging quality.

### 4.2 Defects by Cause

```mermaid
pie showData
    title Defects by cause
    "Coding error" : 18
    "Design omission or ambiguity" : 9
    "Specification misunderstanding" : 4
    "Test error" : 3
```

### 4.3 Defect Convergence

| Week | New defects | Cumulative | Closed | Open |
|---|---|---|---|---|
| W1 | 12 | 12 | 8 | 4 |
| W2 | 14 | 26 | 7 | 11 |
| W3 | 6 | 32 | 15 | 2 |
| W4 | 2 | 34 | 3 | 1 |

New defects per week decreased from 14 to 2, indicating convergence.

## 5. Quality Evaluation

> 📝 **Guidance:** Evaluate each module by combining test density and defect density. Explain every module outside the expected range and the action taken.

| Test density \ Defect density | Below range | Within range | Above range |
|---|---|---|---|
| **Above range** | Good quality, or redundant tests — check | Good | Quality issue — investigate design and code |
| **Within range** | Possibly weak tests — check assertions | **Good (expected)** | Quality issue — additional review |
| **Below range** | Insufficient testing — add tests | Insufficient testing — add tests | Serious — stop and analyze |

| Module | Position in matrix | Evaluation and action |
|---|---|---|
| Order | Within / within | Good. 3 High defects were boundary errors in discount logic; a horizontal check of similar logic found no further issues. |
| Payment | Within / below | Low defect density. Assertion review performed on 40 cases; strengthened 6 tests, found 1 more defect (counted). Judged acceptable. |
| Inventory | Within / within | Good. |

## 6. Open Defects and Deviations

| Defect ID | Module | Severity | Summary | Plan | Due date |
|---|---|---|---|---|---|
| DEF-0141 | Payment | Medium | Timeout error code differs from design (`ORD-E900` vs `PAY-E900`) | Fix before integration test starts | YYYY-MM-DD |

## 7. Conclusion and Conditions

| Item | Value |
|---|---|
| Exit criteria met | Yes, except Payment C1 coverage (88% vs 90%) |
| Conditions | Add branch tests for Payment retry logic and fix DEF-0141 within 5 business days |
| Residual risks | Payment gateway sandbox differences — covered in external integration test |
| Recommendation | Proceed to integration test |

## 8. Lessons Learned

- Boundary defects concentrated in discount rules; add a decision table template to the design for future rule changes.
- Fake repository for inventory reduced test time by 60%; reuse in other modules.

## 9. Attachments

- CI test result report: `{{LINK}}`
- Coverage report: `{{LINK}}`
- Defect list (issue tracker query): `{{LINK}}`
