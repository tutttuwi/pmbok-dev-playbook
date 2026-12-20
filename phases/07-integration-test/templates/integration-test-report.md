# Integration Test Report

[English](integration-test-report.md) | [日本語](integration-test-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-ITR-001 |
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

> 📝 **Guidance:** Three to five sentences for decision makers: what was tested, whether exit criteria are met, the main remaining risks, and the recommendation (proceed / proceed with conditions / do not proceed).

| Item | Value |
|---|---|
| Test period | YYYY-MM-DD to YYYY-MM-DD |
| Tested build | {{VERSION}} |
| Recommendation | Proceed / Proceed with conditions / Do not proceed |

## 2. Scope and Deviations from Plan

| Item | Planned | Actual | Reason / impact |
|---|---|---|---|
| Increments | 4 | 4 | — |
| Integration approach | Sandwich | Sandwich | — |
| Stubs remaining at end | 0 | 1 (report service) | Delivered late; carried to EIT with approval CR-042 |

## 3. Execution Results

| Increment | Planned cases | Executed | Passed | Failed | Blocked | Pass rate |
|---|---|---|---|---|---|---|
| 1 | 40 | 40 | 39 | 1 | 0 | 97.5% |
| 2 | 55 | 55 | 54 | 1 | 0 | 98.2% |
| Total | | | | | | |

| Coverage item | Target | Actual |
|---|---|---|
| Interface coverage | 100% | |
| High priority cases executed | 100% | |

## 4. Defect Summary

| Severity | Found | Fixed and verified | Open | Deferred (approved) |
|---|---|---|---|---|
| Critical | 0 | 0 | 0 | 0 |
| High | 3 | 3 | 0 | 0 |
| Medium | 12 | 10 | 0 | 2 |
| Low | 8 | 5 | 0 | 3 |

### 4.1 Root-Cause Phase Analysis

| Injected in | Count | Share | Observation |
|---|---|---|---|
| Basic design | 2 | 9% | Ambiguous error code definitions |
| Detailed design | 7 | 30% | Missing timeout values in API spec |
| Implementation | 11 | 48% | Field mapping errors |
| Environment / data | 3 | 13% | Excluded from density metrics |

## 5. Defect Convergence (Reliability Growth)

> 📝 **Guidance:** Plot cumulative defects against cumulative executed cases (or test days). Describe the curve in words: a flattening curve indicates convergence. If defects are still rising in the last part of execution, explain why exit is still acceptable or propose additional testing.

```mermaid
xychart-beta
    title "Cumulative defects vs executed cases"
    x-axis "Executed cases" [20, 40, 60, 80, 100, 120, 140, 160]
    y-axis "Cumulative defects" 0 --> 30
    line [4, 9, 14, 18, 20, 22, 22, 23]
```

- Interpretation: The curve flattened after 120 cases; only one Low defect was found in the last 40 cases. Convergence criterion met.

## 6. Open Issues and Deferred Defects

| ID | Summary | Severity | Disposition | Owner | Target |
|---|---|---|---|---|---|
| DEF-0231 | Sort order of search results differs for equal timestamps | Medium | Fix in next build before SIT | | YYYY-MM-DD |

## 7. Quality Evaluation

| Exit criterion | Target | Actual | Met |
|---|---|---|---|
| Case execution | 100% | | Yes / No |
| Pass rate | ≥ 98% | | Yes / No |
| Open Critical / High | 0 | | Yes / No |
| Convergence | Flattened | | Yes / No |

## 8. Lessons Learned and Feedback

> 📝 **Guidance:** Record improvements for upstream phases (design, coding standards) and for later test phases. Transfer them to the lessons learned register.

- Add timeout and retry values as mandatory fields in the API specification template.

## 9. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| Test lead | | | |
| Tech lead | | | |
| PM | | | |
