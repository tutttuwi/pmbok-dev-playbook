# Unit Test Plan: {{SYSTEM_NAME}}

[English](unit-test-plan.md) | [日本語](unit-test-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-UT-001 |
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

## 1. Purpose and Scope

> 📝 **Guidance:** State which release, subsystems, and modules are covered. Name what is excluded (for example generated code, third-party libraries, pure configuration) and why.

| Item | Value |
|---|---|
| Release / increment | {{RELEASE}} |
| In scope | Order, Payment, and Inventory modules (application and domain layers) |
| Out of scope | Generated API client code, framework configuration classes, UI layout code (covered by component and visual tests) |
| Test basis | Detailed design {{PROJECT}}-DD-001 to DD-004, story acceptance criteria |

## 2. Test Approach

| Item | Approach |
|---|---|
| Definition of a unit | A class or function with its collaborators replaced by test doubles; domain objects may be used directly |
| Test style | Automated, executed in CI on every pull request; test-first recommended for business rules |
| Test design techniques | Equivalence partitioning, boundary value analysis, decision tables, state transition testing (for stateful objects) |
| Test doubles | Stubs for external services, fakes or in-memory repositories for persistence, controllable clock |
| Database access code | Tested against a real database in a container (repository tests), not mocked |
| Manual unit testing | Not used, except for exploratory checks that are later automated |

## 3. Risk-Based Test Depth

> 📝 **Guidance:** Classify modules by risk and assign test depth accordingly. Risk considers business impact, complexity, change frequency, and security relevance.

| Risk level | Example modules | Coverage target | Additional techniques |
|---|---|---|---|
| High | Price calculation, payment, authorization | C0 ≥ 95%, C1 ≥ 90% | Full decision table, mutation testing |
| Medium | Order workflow, inventory reservation | C0 ≥ 90%, C1 ≥ 80% | Boundary values, state transitions |
| Low | Simple mappers, read-only queries | C0 ≥ 80%, C1 ≥ 70% | Equivalence partitioning |

## 4. Coverage Criteria

| Criterion | Definition | Measured by |
|---|---|---|
| Statement coverage (C0) | Ratio of executable statements executed at least once | {{COVERAGE_TOOL}} |
| Branch coverage (C1) | Ratio of decision outcomes (true/false of each branch) executed at least once | {{COVERAGE_TOOL}} |
| Requirement coverage | Business rules and error codes in the design that have at least one test | Traceability tags in test names or IDs |

- Coverage is measured per module and on changed code per pull request.
- Exclusions (for example generated code) are configured in the coverage tool and listed in the report.

## 5. Test Environment and Tools

| Item | Value |
|---|---|
| Test framework | {{TEST_FRAMEWORK}} |
| Mocking library | {{MOCK_LIBRARY}} |
| Coverage tool | {{COVERAGE_TOOL}} |
| CI | {{CI_SYSTEM}} |
| Test data | Builders and fixtures in the repository; no production data |

## 6. Defect Management

| Item | Rule |
|---|---|
| When to log | After a unit is declared ready for unit test (merged to `main` or handed to a reviewer) |
| Where | Issue tracker, type "Defect", phase "UT" |
| Severity | Critical / High / Medium / Low per the [defect management guideline](../../../management/templates/defect-management-guideline.md) |
| Cause category | Design, coding, specification ambiguity, test error, environment |
| Retest | Fix includes a regression test; retest in CI |

## 7. Entry and Exit Criteria

| Type | Criteria |
|---|---|
| Entry | Code compiles and passes static analysis; design approved; test environment ready |
| Exit | 100% of planned tests executed and passing; coverage targets met per risk level; no open Critical/High defects; quality metrics within range or explained; report approved |
| Suspension | CI unavailable for more than 1 day, or more than 20% of tests blocked by an environment issue |
| Resumption | Cause resolved and confirmed by the Tech Lead |

## 8. Quality Targets

| Metric | Target (example) | Action if outside |
|---|---|---|
| Test density | 50-150 cases / KLOC | Check missing techniques or over-fragmented tests |
| Defect density | 2-8 defects / KLOC | Low: check test strength; High: check design and code quality |
| Pass rate at exit | 100% | Block gate |

## 9. Schedule and Responsibilities

```mermaid
gantt
    title Unit test schedule (example)
    dateFormat YYYY-MM-DD
    section Order module
    Test design        :a1, 2026-05-01, 5d
    Implementation and execution :a2, after a1, 10d
    section Payment module
    Test design        :b1, 2026-05-06, 5d
    Implementation and execution :b2, after b1, 10d
    section Reporting
    Quality analysis and report :c1, after b2, 3d
```

| Module | Developer | Reviewer | Planned test cases | Due date |
|---|---|---|---|---|
| Order | {{NAME}} | {{NAME}} | 320 | YYYY-MM-DD |
| Payment | {{NAME}} | {{NAME}} | 180 | YYYY-MM-DD |

## 10. Deliverables

- Unit test specification (per module, or test code with traceability tags)
- CI test result and coverage reports (archived)
- Unit test report

## 11. Risks and Assumptions

| No. | Risk / assumption | Mitigation |
|---|---|---|
| 1 | Payment gateway sandbox behavior differs from production | Use contract tests and confirm in external integration test |
