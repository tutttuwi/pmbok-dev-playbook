# External Integration Test Report: AOMS

[English](08-external-integration-test-report.md) | [日本語](08-external-integration-test-report.ja.md)

> Filled-in example for the fictional AOMS project. Template: [external-integration-test-report.md](../../phases/08-external-integration-test/templates/external-integration-test-report.md).

| Item | Value |
|---|---|
| Document ID | AOMS-EITR-001 |
| Version | 1.0 |
| Status | Approved |
| Author | Kobayashi (QA lead) |
| Reviewers | Watanabe (Architect / Tech lead), Kimura (ERP team manager, IT Division), Shimizu (carrier technical lead) |
| Approver | Takahashi (PM) |
| Last updated | 2027-11-01 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-10-27 | Kobayashi | Initial draft |
| 0.9 | 2027-10-29 | Kobayashi | Added carrier re-test results (EIT-D-004, EIT-D-009) |
| 1.0 | 2027-11-01 | Kobayashi | Approved after joint sign-off |

## 1. Summary

All five external interfaces of AOMS were tested against the ERP test environment, the carrier sandbox, and the e-mail service. 104 of 104 cases passed after re-testing. 14 defects were found; 9 of them on the carrier shipping API (IF-003), including a duplicate shipment request after a timeout retry, which is fixed with an idempotency key. One Low defect owned by the carrier remains open with no user impact. **Recommendation: proceed to system integration test**, on condition that the carrier production allow-list (#FW-311) is activated and checked in the release runbook.

| Item | Value |
|---|---|
| Test period | 2027-09-27 to 2027-10-29 |
| Tested build | v1.0.0-rc.3 |
| Counterparts in scope | 3 (ERP team of the IT Division, carrier, e-mail service) |
| Recommendation | Proceed with conditions |

## 2. Results by Counterpart and Interface

| IF ID | Counterpart | Cases planned | Passed | Failed | Blocked | Conformance checks | Status |
|---|---|---|---|---|---|---|---|
| IF-001 | ERP — order registration (message queue, async) | 38 | 38 | 0 | 0 | 14 / 14 | Passed |
| IF-002 | ERP — stock inquiry (sync API) | 16 | 16 | 0 | 0 | 6 / 6 | Passed |
| IF-003 | Carrier — shipping API (external company) | 30 | 30 | 0 | 0 | 11 / 11 | Passed after re-test |
| IF-004 | ERP — customer master (daily batch file) | 12 | 12 | 0 | 0 | 9 / 9 | Passed |
| IF-005 | E-mail service (order confirmation, password reset) | 8 | 8 | 0 | 0 | 4 / 4 | Passed |
| **Total** | | **104** | **104** | **0** | **0** | **44 / 44** | |

### 2.1 Abnormal-Case Coverage

| IF ID | Error codes | Timeout | Retry | Idempotency / duplication | Outage / recovery |
|---|---|---|---|---|---|
| IF-001 | 12 / 12 (each code tested individually) | Consumer acknowledgment timeout tested | Tested (transient errors) | Duplicate message suppressed by order number — tested | ERP stopped 30 min: messages buffered, backlog drained in 6 min |
| IF-002 | 5 / 5 | Tested (2 s → "stock unknown" shown) | No retry by design; cache fallback tested | N/A (read only) | Tested (cache fallback, ADR-003) |
| IF-003 | 9 / 9 | Tested (10 s) | Tested | Tested after fix (`Idempotency-Key` header) | Tested (requests held and sent on recovery) |
| IF-004 | 4 / 4 | N/A (batch) | Resend tested | Duplicate file tested | Partial file tested |
| IF-005 | 6 / 6 | Tested | Tested | Tested (message ID) | Tested (mails queued) |

## 3. Defects

| Owner side | Critical | High | Medium | Low | Open |
|---|---|---|---|---|---|
| Our system | 0 | 2 | 3 | 2 | 0 |
| Counterpart | 0 | 1 | 1 | 1 | 1 |
| Specification | 0 | 1 | 2 | 0 | 0 |
| Environment | 0 | 0 | 1 | 0 | 0 |
| **Total (14)** | **0** | **4** | **7** | **3** | **1** |

By counterpart: carrier (IF-003) 9, ERP (IF-001, IF-002, IF-004) 4, e-mail service (IF-005) 1.

| Defect ID | Summary | Owner side | Severity | Disposition |
|---|---|---|---|---|
| EIT-D-004 | Carrier API timeout (10 s) followed by automatic retry created a second shipment request for the same order | Our system | High | Fixed: every shipment request carries an `Idempotency-Key` header (order number + shipment sequence) and retries reuse the same key. 3 timeout/retry scenarios re-tested, 0 duplicates |
| EIT-D-009 | Carrier sandbox returned HTTP 500 instead of 409 when an idempotency key was reused | Counterpart | High | Carrier fixed the sandbox on 2027-10-18; re-tested |
| EIT-D-002 | ERP order message carried the wrong delivery date for orders placed between 15:00 and 17:00 (new cut-off from CR-003) | Our system | High | Fixed in mapping; re-tested with ERP team |
| EIT-D-011 | Carrier accepts 30 characters per address line; the interface specification stated 40 | Specification | High | IF-003 specification v1.3; input validation and address split rule added |
| EIT-D-013 | Carrier address-validation errors are returned in English only | Counterpart | Low | Open. Carrier fix planned for its 2027-12 release. AOMS maps error codes to Japanese messages, so no user impact |

## 4. Coordination Results

| Item | Planned | Actual | Notes |
|---|---|---|---|
| Test slots booked with carrier | 6 | 8 | Two extra re-test slots for EIT-D-004 and EIT-D-009 |
| Test slots booked with ERP team | 5 | 5 | |
| Connection lead time, carrier (avg) | 20 days | 26 days | Allow-list approval at the carrier took longer |
| Joint triage meetings | 5 | 7 | Weekly with ERP team; twice-weekly with carrier in October |

## 5. Environment Differences and Residual Risks

| IF ID | Difference | Residual risk | Mitigation |
|---|---|---|---|
| IF-001 | ERP test environment holds about 1/10 of production data and runs one consumer | Throughput at morning peak not observed with real ERP | Covered in performance test with ERP simulator; queue depth monitored after go-live |
| IF-003 | Sandbox rate limit 5 req/s, production 20 req/s; tracking statuses are simulated | Real status transitions and throttling not observed | Production connectivity check in release runbook; monitor HTTP 429 rate during hypercare |
| IF-004 | Test file had 120 companies; production file has about 800 companies | Load time | Full-size file loaded in system test and in both cutover rehearsals |

## 6. Production Readiness Items

| Item | IF-001 | IF-002 | IF-003 | IF-004 | IF-005 |
|---|---|---|---|---|---|
| Production endpoint confirmed | Yes | Yes | Yes | Yes | Yes |
| Production certificate / key requested | Yes (queue credentials) | Yes | Yes (API key, expiry 2029-01-31) | N/A | Yes (DKIM key for sender domain) |
| Firewall / allow list requested | Yes (#FW-302) | Yes (#FW-302) | Yes (#FW-311, carrier activates on cutover day) | Yes (#FW-303) | Yes |
| Production connectivity check in runbook | Yes | Yes | Yes | Yes | Yes |

## 7. Lessons Learned

- Agree idempotency support with every external "create" API during basic design. The carrier supported idempotency keys, but AOMS did not use them until EIT-D-004.
- Book counterpart test slots, including re-test slots, at G2. Carrier slots were available only with three weeks' notice.
- The ERP mock built for R-01 let us start integration design before the ERP specification arrived; 4 ERP defects in this phase is lower than planned (10).

## 8. Joint Sign-off

| Party | Role | Name | Date | Decision |
|---|---|---|---|---|
| Our project | Test lead | Kobayashi | 2027-11-01 | Approved |
| Our project | PM | Takahashi | 2027-11-01 | Approved with condition (#FW-311) |
| IT Division | ERP team manager | Kimura | 2027-11-01 | Approved |
| Carrier (external company) | Technical lead | Shimizu | 2027-11-01 | Approved; EIT-D-013 tracked by carrier |
