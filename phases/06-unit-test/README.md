# Phase 06: Unit Test

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Unit Test verifies that each unit (function, class, module, or component) built in [Implementation](../05-implementation/README.md) behaves as specified in the [Detailed Design](../04-detailed-design/README.md), in isolation from its dependencies. It is the cheapest level at which to find logic errors, boundary mistakes, and error-handling gaps.

In this playbook, unit testing is performed by developers, mostly as automated tests that run in CI on every change. This phase adds the planning, measurement, and reporting needed to demonstrate to the project and the customer that the unit level is complete before [Integration Test (internal)](../07-integration-test/README.md) begins.

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Executing, Monitoring and Controlling |
| Performance domains (8th) | Scope, Schedule, Risk, Governance |
| Knowledge areas (6th) | Quality, Integration, Schedule, Risk |
| Principles most relevant | Embed quality into processes and deliverables; Focus on value |

- **Quality control**: unit test results, coverage, and defect data are the first objective quality evidence for the code. Use them to decide whether a unit is ready for integration.
- **Monitoring and controlling**: compare planned vs. actual test cases, defects found vs. expected, and coverage per module. Outliers trigger analysis, not automatic acceptance.
- **Risk**: allocate more test depth to high-risk units (complex logic, money, security, shared components) instead of applying a uniform effort.
- **Focus on value**: aim tests at behavior that matters to users and operations. A high coverage number with weak assertions has little value.

## 3. Entry Criteria

- The unit is implemented, compiles, and passes static analysis in CI.
- The detailed design (or story acceptance criteria) for the unit is approved.
- Unit test plan is approved: coverage criteria, techniques, tools, and exit criteria are agreed.
- Test framework, mocking library, and coverage tooling are configured in the repository.

## 4. Inputs

| Input | Source |
|---|---|
| Detailed design document, API specification, batch job design | [Phase 04](../04-detailed-design/README.md) |
| Source code and existing tests | [Phase 05](../05-implementation/README.md) |
| Coding standards and development workflow | [Coding standards](../05-implementation/templates/coding-standards.md), [Development workflow](../05-implementation/templates/development-workflow.md) |
| Quality management plan (quality targets) | [Quality management plan](../../management/templates/quality-management-plan.md) |
| Defect management guideline | [Defect management guideline](../../management/templates/defect-management-guideline.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Create unit test plan<br/>(criteria, tools, targets)"] --> B["Analyze unit specification<br/>(inputs, outputs, rules)"]
    B --> C["Design test cases<br/>(EP, BVA, decision table)"]
    C --> D["Review test cases"]
    D --> E["Implement automated tests"]
    E --> F["Run tests in CI<br/>and measure coverage"]
    F --> G{"Failures or<br/>coverage gaps?"}
    G -->|"Yes"| H["Fix code or tests;<br/>record defects"]
    H --> F
    G -->|"No"| I["Analyze defects<br/>and quality metrics"]
    I --> J["Write unit test report"]
    J --> K["Phase gate review"]
```

1. **Plan.** Write the [unit test plan](templates/unit-test-plan.md): scope, coverage criteria (statement and branch), techniques, environment, defect handling, and exit criteria.
2. **Analyze the specification.** For each unit, list inputs, outputs, business rules, states, and error conditions from the design.
3. **Design test cases.** Apply equivalence partitioning, boundary value analysis, and decision tables. Record them in the [unit test specification](templates/unit-test-specification.md) or directly as well-named automated tests with a traceability tag.
4. **Review test cases.** A peer checks that tests cover the rules and error paths, not just the happy path.
5. **Implement and run.** Automate tests and run them in CI. Use test doubles for databases, external services, and the clock.
6. **Measure.** Collect statement (C0) and branch (C1) coverage, test counts, and defects per module.
7. **Fix and retest.** Record defects that escape the developer's own work-in-progress (see Section 8), fix them, and add regression tests.
8. **Report.** Summarize results, metrics, quality evaluation, and residual risks in the [unit test report](templates/unit-test-report.md).

## 6. Deliverables

| Deliverable | Template | Owner | Notes |
|---|---|---|---|
| Unit test plan | [unit-test-plan.md](templates/unit-test-plan.md) | Tech Lead | One per project or release |
| Unit test specification | [unit-test-specification.md](templates/unit-test-specification.md) | Developers | Per module; may be generated from test code |
| Automated unit tests | Repository | Developers | Run on every PR |
| Coverage and test result reports | CI system | Developers | Archived per release |
| Unit test report | [unit-test-report.md](templates/unit-test-report.md) | Tech Lead | Input to the phase gate |
| Review record | [review-checklist.md](checklists/review-checklist.md) | PMO/QA | Plan, specification, and report reviews |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| Unit test plan | I | C | C | | A | R | C | | C |
| Test case design | | | I | | A | R | C | | C |
| Test case review | | | C | | A | R | R | | |
| Test implementation and execution | | I | | | A | R | | | |
| Defect fixing | | I | I | | A | R | | | |
| Quality analysis and report | I | C | R | | A | R | C | | |
| Phase gate approval | C | A | R | I | R | I | C | | I |

## 8. Reviews and Quality Gate

Defects found by a developer's own tests before the code is pushed are not logged. Defects found after the unit is declared ready for unit test (for example by a peer's test review or CI on main) are logged with category and severity according to the [defect management guideline](../../management/templates/defect-management-guideline.md).

Exit criteria:

- [ ] All planned test cases are executed; pass rate is 100% (or remaining failures are approved deviations with tickets).
- [ ] Coverage targets are met per module, for example statement (C0) ≥ 90% and branch (C1) ≥ 80% for business logic. Exclusions are listed with reasons.
- [ ] All Critical and High defects are fixed and retested; Medium and Low defects have an agreed plan.
- [ ] Defect density and test density are within the expected range, or outliers are analyzed and explained.
- [ ] The unit test report is reviewed with the [review checklist](checklists/review-checklist.md) and approved.
- [ ] The gate decision is recorded in the [phase gate review record](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Formula | Example target |
|---|---|---|
| Test density | Test cases / KLOC | 50-150 per KLOC (business logic) |
| Defect density | Logged unit test defects / KLOC | 2-8 per KLOC; investigate outside range |
| Statement coverage (C0) | Executed statements / total statements | ≥ 90% |
| Branch coverage (C1) | Executed branches / total branches | ≥ 80% |
| Pass rate | Passed / executed test cases | 100% at exit |
| Defect convergence | Cumulative defects over time (reliability growth curve) | Curve flattening before exit |
| Mutation score (optional) | Killed mutants / total mutants | ≥ 60% for critical modules |

> Targets above are examples. Set them from your organization's historical data and the risk level of each module. A module with zero defects and high density of tests may be excellent, or the tests may be weak — check the assertions.

## 10. Common Pitfalls

- **Coverage as the goal.** Tests that execute code without meaningful assertions inflate coverage and catch nothing.
- **Only happy paths.** Most production incidents come from error paths, boundaries, and unexpected input.
- **Brittle tests.** Over-mocking internal details makes refactoring painful. Test behavior through public interfaces.
- **Non-deterministic tests.** Dependence on time, randomness, network, or order causes flaky builds and lost trust.
- **Manual unit tests with screenshots.** Evidence-heavy manual unit testing is slow and does not support regression. Automate and use CI reports as evidence.
- **Hiding defects.** If no defects are ever logged, quality analysis is impossible. Agree clearly on when logging starts.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Agile / continuous delivery | No separate phase: unit tests are part of the Definition of Done; the report is a CI dashboard snapshot per release. |
| Contracted development (Japan SI style) | Keep the unit test specification and report as formal deliverables; agree on coverage criteria (C0/C1) and defect density targets in the contract. |
| Legacy code without tests | Add characterization tests around areas being changed; set coverage targets on changed code only. |
| Safety- or finance-critical logic | Add MC/DC or full decision table coverage and mutation testing for critical modules. |
| UI-heavy front end | Combine component tests with visual regression tests; adjust coverage targets for view code. |

See [tailoring guidance](../../docs/tailoring.md).

## 12. References

- ISO/IEC/IEEE 29119 — software testing processes, documentation, and techniques
- ISTQB Foundation syllabus — test design techniques (equivalence partitioning, boundary value analysis, decision tables)
- IPA Common Frame (SLCP-JCF) — software unit test
- ISO/IEC 25010 — functional suitability and maintainability
- [Review process](../../docs/review-process.md), [Glossary](../../docs/glossary.md)

---

[← Previous phase: Implementation](../05-implementation/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase: Integration Test (internal) →](../07-integration-test/README.md)
