# Unit Test Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the unit test plan, unit test specifications (or test code), and the unit test report. Record `OK`, `NG`, or `N/A` in the Result column and give a reason for every `N/A`. See the [review process](../../../docs/review-process.md).

## 1. Test Plan

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| UT-01 | Scope and exclusions (generated code, libraries) are stated with reasons. | Must | | |
| UT-02 | Coverage criteria are defined as statement (C0) and branch (C1) targets per module or risk level. | Must | | |
| UT-03 | Test design techniques to apply are specified (equivalence partitioning, boundary values, decision tables, state transitions). | Must | | |
| UT-04 | Test depth is assigned by risk; high-risk modules receive stricter targets. | Should | | |
| UT-05 | Entry, exit, suspension, and resumption criteria are measurable. | Must | | |
| UT-06 | Defect logging start point, severity, and cause categories are defined. | Must | | |
| UT-07 | Quality targets (test density, defect density) are set from a baseline, with actions for out-of-range values. | Should | | |

## 2. Test Design and Specification

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| UT-08 | Every business rule and error code of the unit in the detailed design is covered by at least one test case. | Must | | |
| UT-09 | Valid and invalid equivalence partitions are identified for each input. | Must | | |
| UT-10 | Boundary values (on, just below, just above) are tested for every numeric, length, and date limit. | Must | | |
| UT-11 | Combinations of conditions are covered with a decision table where rules depend on several conditions. | Should | | |
| UT-12 | Stateful objects are tested for all valid transitions and representative invalid transitions. | Should | | |
| UT-13 | Error paths are tested: exceptions, timeouts from dependencies, null or empty input. | Must | | |
| UT-14 | Expected results are concrete values, not "works correctly". | Must | | |
| UT-15 | Each test case has a unique ID traceable to the design (in the specification or in test names or tags). | Must | | |

## 3. Test Code Quality

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| UT-16 | Tests are automated and run in CI on every pull request. | Must | | |
| UT-17 | Tests are deterministic: time, randomness, and external systems are controlled. | Must | | |
| UT-18 | Tests are independent and can run in any order and in parallel. | Must | | |
| UT-19 | Assertions verify outcomes and side effects, not only that code ran without error. | Must | | |
| UT-20 | Test doubles replace only external dependencies; internal implementation details are not over-mocked. | Should | | |
| UT-21 | Test names describe behavior and condition, and tests follow Arrange-Act-Assert. | Should | | |
| UT-22 | Test data contains no real personal data or secrets. | Must | | |

## 4. Execution and Coverage

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| UT-23 | All planned test cases were executed against the identified build or commit. | Must | | |
| UT-24 | C0 and C1 coverage meet the targets per module, and exclusions are justified. | Must | | |
| UT-25 | Uncovered branches were reviewed and either tested or explained (for example defensive code). | Should | | |
| UT-26 | Failed and blocked cases are linked to defects or issues with owners. | Must | | |
| UT-27 | Flaky tests are quarantined and tracked, not silently retried. | Should | | |

## 5. Defect Management and Quality Analysis

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| UT-28 | Defects are recorded with severity, cause category, module, and fix status. | Must | | |
| UT-29 | All Critical and High defects are fixed and retested with a regression test. | Must | | |
| UT-30 | Defect density and test density are calculated per module and compared with targets. | Must | | |
| UT-31 | Modules outside the expected range are analyzed and the actions are recorded. | Must | | |
| UT-32 | Defect convergence (new defects over time) is shown and supports the exit decision. | Should | | |
| UT-33 | Root causes found in clusters of defects are checked horizontally in similar code. | Should | | |

## 6. Report and Decision

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| UT-34 | The report states a clear conclusion, conditions, and residual risks. | Must | | |
| UT-35 | Results, coverage, and defect figures in the report are consistent with CI and the issue tracker. | Must | | |
| UT-36 | Open defects and deviations have owners, plans, and due dates. | Must | | |
| UT-37 | Lessons learned are captured and fed back to standards or design templates. | Should | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Review type | Peer review / Inspection |
| Reviewers | |
| Scope (documents, modules, versions) | |
| Review effort (person-hours) | |
| Defects — Critical / High / Medium / Low | 0 / 0 / 0 / 0 |
| Decision | Approved / Approved with conditions / Re-review required |
| Conditions and follow-up | |
