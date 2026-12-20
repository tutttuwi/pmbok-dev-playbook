# External Integration Test Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the external integration test plan, the interface test specification, and the external integration test report. Record `OK`, `NG`, or `N/A` for every item and explain every `NG` and `N/A`.

## 1. Scope and Counterpart Coordination

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-01 | Every external interface in the basic design is listed with counterpart, direction, protocol, frequency, and volume. | Must | | |
| EIT-02 | Out-of-scope interfaces are listed with a reason and the alternative assurance. | Must | | |
| EIT-03 | Business and technical contacts and an escalation path are recorded for every counterpart. | Must | | |
| EIT-04 | The connection schedule is agreed in writing with each counterpart, including re-test slots. | Must | | |
| EIT-05 | Dependencies on firewall, DNS, certificate, and credential readiness are on the schedule. | Must | | |
| EIT-06 | Contractual constraints (test support, environment use, data handling, NDA) are checked. | Should | | |
| EIT-07 | The counterpart's roles and responsibilities during the test are documented. | Should | | |

## 2. Environments, Endpoints, and Security

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-08 | Endpoints, ports, source IPs, and the counterpart environment type are recorded per interface. | Must | | |
| EIT-09 | Certificates, keys, and API credentials have an owner, a storage location (vault), and an expiry date. | Must | | |
| EIT-10 | No secret values are written in documents, tickets, or evidence. | Must | | |
| EIT-11 | TLS versions, cipher suites, and certificate chains match the agreed security requirements. | Must | | |
| EIT-12 | Differences between counterpart test environments and production are documented. | Must | | |

## 3. Test Data

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-13 | Test data (accounts, IDs, master codes) is agreed and consistent on both sides. | Must | | |
| EIT-14 | Expected responses, including counterpart-triggered error cases, are agreed in advance. | Must | | |
| EIT-15 | Personal and payment data in tests is synthetic or masked; real card numbers are never used. | Must | | |

## 4. Specification Conformance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-16 | Every message type is validated against the agreed schema or layout of the specified version. | Must | | |
| EIT-17 | Character set, line endings, padding, numeric formats, and date/time formats are verified. | Must | | |
| EIT-18 | Code values are verified against the shared code tables, including unknown or new codes. | Must | | |
| EIT-19 | Boundary values for lengths, amounts, and record counts are tested. | Must | | |
| EIT-20 | For file interfaces, header/trailer, record counts, and control totals are verified. | Should | | |

## 5. Abnormal Cases and Resilience

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-21 | Every error code the counterpart can return is tested, and its handling (message, retry or not, alert) is verified. | Must | | |
| EIT-22 | Connect and read timeouts are tested with values that match the design. | Must | | |
| EIT-23 | Retry count, back-off, and the stop condition are tested; non-retryable errors are not retried. | Must | | |
| EIT-24 | Idempotency is verified: resending the same request does not cause duplicate effects. | Must | | |
| EIT-25 | Duplicate or out-of-order delivery (messages or files) is handled as designed. | Must | | |
| EIT-26 | Behavior during counterpart outage or maintenance (circuit breaker, queueing, user message) is tested. | Should | | |
| EIT-27 | Recovery and reconciliation after an unknown result (timeout) are tested. | Must | | |
| EIT-28 | Rate-limit responses from the counterpart are handled without data loss. | Should | | |

## 6. Execution, Defects, and Evidence

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-29 | Each case records slot, build, executors on both sides, result, and evidence. | Must | | |
| EIT-30 | Request/response logs or file hashes are kept as evidence with sensitive data masked. | Must | | |
| EIT-31 | Defects are classified by owner side (ours, counterpart, specification, environment). | Must | | |
| EIT-32 | Specification defects are reflected in a new specification version agreed by both parties. | Must | | |
| EIT-33 | A shared defect list is maintained and reviewed in joint triage meetings. | Should | | |

## 7. Report and Readiness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| EIT-34 | Results are reported per counterpart and per interface against exit criteria. | Must | | |
| EIT-35 | Residual risks from environment differences have mitigations (performance test, production check, monitoring). | Must | | |
| EIT-36 | Production endpoints, certificates, allow lists, and credentials are requested and tracked. | Must | | |
| EIT-37 | A production connectivity check is included in the release runbook. | Should | | |
| EIT-38 | Joint sign-off is obtained from every counterpart. | Must | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewed document(s) and version | |
| Reviewers (incl. counterpart) | |
| Scope | Plan / Specification / Report |
| Defects found (Critical / High / Medium / Low) | / / / |
| Decision | Approved / Approved with conditions / Rework required |
| Conditions and follow-up | |
