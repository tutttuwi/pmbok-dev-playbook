# External Integration Test Report

[English](external-integration-test-report.md) | [日本語](external-integration-test-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-EITR-001 |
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

> 📝 **Guidance:** State per counterpart whether the interfaces are ready for system integration test and production, the main residual risks, and the recommendation.

| Item | Value |
|---|---|
| Test period | YYYY-MM-DD to YYYY-MM-DD |
| Tested build | {{VERSION}} |
| Counterparts in scope | 3 |
| Recommendation | Proceed / Proceed with conditions / Do not proceed |

## 2. Results by Counterpart and Interface

| IF ID | Counterpart | Cases planned | Passed | Failed | Blocked | Conformance checks | Status |
|---|---|---|---|---|---|---|---|
| IF-EXT-001 | Payment provider | 24 | 24 | 0 | 0 | 12 / 12 | Passed |
| IF-EXT-002 | Core banking host | 15 | 14 | 0 | 1 | 8 / 8 | Passed with condition |
| IF-EXT-003 | Identity provider | 10 | 10 | 0 | 0 | 5 / 5 | Passed |

### 2.1 Abnormal-Case Coverage

| IF ID | Error codes | Timeout | Retry | Idempotency / duplication | Outage / recovery |
|---|---|---|---|---|---|
| IF-EXT-001 | 9 / 9 | Tested | Tested | Tested | Tested |
| IF-EXT-002 | 3 / 3 | N/A (batch) | Resend tested | Duplicate file tested | Partial file tested |

## 3. Defects

| Owner side | Critical | High | Medium | Low | Open |
|---|---|---|---|---|---|
| Our system | 0 | 2 | 4 | 3 | 0 |
| Counterpart | 0 | 1 | 1 | 0 | 1 |
| Specification | 0 | 1 | 2 | 0 | 0 |
| Environment | — | — | — | — | 0 |

| Defect ID | Summary | Owner side | Severity | Disposition |
|---|---|---|---|---|
| DEF-0310 | Half-width katakana in name field rejected by host | Specification | High | Spec v1.4 adds conversion rule; fixed and re-tested |

## 4. Coordination Results

| Item | Planned | Actual | Notes |
|---|---|---|---|
| Test slots booked | 8 | 9 | One extra re-test slot with host |
| Connection lead time (avg) | 15 days | 19 days | Firewall approval delay at counterpart |
| Joint triage meetings | 6 | 7 | |

## 5. Environment Differences and Residual Risks

> 📝 **Guidance:** List every known difference between the counterpart test environment and production, and how the residual risk is handled (for example, a production connectivity check in the release runbook).

| IF ID | Difference | Residual risk | Mitigation |
|---|---|---|---|
| IF-EXT-001 | Sandbox rate limit 10 req/s; production 100 req/s | Throttling behavior at peak not observed | Covered in performance test with simulator; monitor 429 rate after go-live |
| IF-EXT-002 | Verification file has 200k records; production up to 1.2M | Load time | Measured in performance test |

## 6. Production Readiness Items

| Item | IF-EXT-001 | IF-EXT-002 | IF-EXT-003 |
|---|---|---|---|
| Production endpoint confirmed | Yes | Yes | Yes |
| Production certificate / key requested | Yes (expiry YYYY-MM-DD) | Yes | N/A |
| Firewall / allow list requested | Yes (#FW-201) | Yes | Yes |
| Production connectivity check in runbook | Yes | Yes | Yes |

## 7. Lessons Learned

- Book counterpart slots at basic design; two slots were only available with three weeks' notice.

## 8. Joint Sign-off

| Party | Role | Name | Date | Decision |
|---|---|---|---|---|
| Our project | Test lead | | | |
| Our project | PM | | | |
| Payment provider | Technical lead | | | |
| Core banking host | Department lead | | | |
