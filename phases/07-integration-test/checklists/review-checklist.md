# Integration Test Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the integration test plan, the integration test specification, and the integration test report. Record a result for every item: `OK`, `NG`, or `N/A`. Explain every `NG` and `N/A` in Notes.

## 1. Plan: Strategy and Scope

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IT-01 | In-scope and out-of-scope components and interfaces are listed; external interfaces are assigned to the external integration test. | Must | | |
| IT-02 | The integration approach (top-down, bottom-up, sandwich) is stated with a reason; big-bang is justified if used. | Must | | |
| IT-03 | Increments are defined with components, stubs/drivers, and dates consistent with the build schedule. | Must | | |
| IT-04 | Every stub and driver has an owner, a build method, and a planned removal point. | Must | | |
| IT-05 | Stubs for independently evolving services are kept in sync by contract tests or generated from the specification. | Should | | |
| IT-06 | Entry, suspension, resumption, and exit criteria are quantitative. | Must | | |
| IT-07 | Exit thresholds match the quality management plan. | Must | | |
| IT-08 | Integration test risks (late components, environment instability) have responses. | Should | | |

## 2. Environment and Test Data

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IT-09 | The integration environment is built by the same IaC / pipeline as later environments, and its versions are recorded. | Must | | |
| IT-10 | Test data sets are defined per scenario, reproducible, and resettable. | Must | | |
| IT-11 | Data is isolated per tester or per run to avoid interference. | Should | | |
| IT-12 | No unmasked production personal data is used; masking rules are documented. | Must | | |
| IT-13 | Time-dependent behavior (dates, time zones, batch calendars) can be controlled in the environment. | Should | | |

## 3. Specification: Completeness and Traceability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IT-14 | The interface matrix covers every internal interface, event, and shared table in the detailed design. | Must | | |
| IT-15 | Every interface in the matrix is mapped to at least one test case. | Must | | |
| IT-16 | Test cases trace to detailed design sections and, where applicable, to requirement IDs. | Must | | |
| IT-17 | Normal, boundary, and error-response viewpoints are covered for each interface, or N/A is justified. | Must | | |
| IT-18 | Timeout, retry, and idempotency behavior between components is tested. | Must | | |
| IT-19 | Transaction boundaries, rollback, and compensation across components are tested. | Must | | |
| IT-20 | Concurrency (parallel updates, lock conflicts) is tested for shared resources. | Should | | |
| IT-21 | Out-of-order and duplicated messages/events are tested for asynchronous interfaces. | Should | | |
| IT-22 | Data mapping (code values, encoding, time zones, rounding) is verified end to end between components. | Must | | |
| IT-23 | Batch-to-online and online-to-batch data handoffs are covered. | Should | | |

## 4. Specification: Correctness and Testability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IT-24 | Expected results are observable and specific (response, DB state, event, log), not "works correctly". | Must | | |
| IT-25 | Preconditions and test data are stated for each case. | Must | | |
| IT-26 | Complex cases have a sequence diagram or equivalent explanation agreed with developers. | Should | | |
| IT-27 | Cases are prioritized so that high-risk interfaces are executed first. | Should | | |
| IT-28 | A regression suite for earlier increments is identified and preferably automated. | Should | | |

## 5. Execution and Defect Management

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IT-29 | Every executed case records build, executor, date, result, and evidence. | Must | | |
| IT-30 | Every failed case is linked to a defect record with severity. | Must | | |
| IT-31 | Defects are classified by root-cause phase; environment/data issues are separated. | Must | | |
| IT-32 | Fixed defects are retested and the regression suite is rerun. | Must | | |
| IT-33 | Stub replacements are recorded and the affected cases re-executed with real components. | Must | | |

## 6. Report and Quality Judgment

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IT-34 | Results are reported against every exit criterion with actual values. | Must | | |
| IT-35 | Defect convergence is analyzed with a reliability growth curve and interpreted in text. | Must | | |
| IT-36 | Defect density is compared with the organizational or project baseline, and deviations are explained. | Should | | |
| IT-37 | No Critical or High defects remain open; deferred defects have approved dispositions and owners. | Must | | |
| IT-38 | Deviations from the plan (scope, remaining stubs, schedule) are explained with impact and approval. | Must | | |
| IT-39 | Feedback to upstream phases (design gaps, coding standard updates) is recorded. | Should | | |
| IT-40 | The recommendation (proceed / with conditions / do not proceed) is explicit and justified. | Must | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewed document(s) and version | |
| Reviewers | |
| Scope | Plan / Specification / Report |
| Defects found (Critical / High / Medium / Low) | / / / |
| Decision | Approved / Approved with conditions / Rework required |
| Conditions and follow-up | |
