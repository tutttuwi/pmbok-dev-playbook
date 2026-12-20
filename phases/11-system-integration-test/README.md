# Phase 11: System Integration Test

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Demonstrate that the whole system, integrated with all external systems, supports the business end to end in a production-like environment, and that it is ready for user acceptance testing (UAT) and release. This phase verifies the requirements defined in [Requirements Analysis and Definition](../02-requirements/README.md), its V-model pair.

Unlike earlier test levels, the unit of testing is a **business scenario** (for example "order received → stock allocated → shipped → invoiced → month-end closing"), not a screen or an interface. The phase also confirms the non-functional and operational aspects that only become visible when everything runs together: failover, backup and restore, batch windows, data migration, and operations procedures.

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Executing; Monitoring and Controlling |
| Performance domains (8th) | Scope, Stakeholders, Schedule, Risk, Governance |
| Knowledge areas (6th) | Quality, Scope, Stakeholder, Schedule, Integration |
| Principles most relevant | Focus on value; Embed quality into processes and deliverables; Adopt a holistic view |

- **Scope:** this is where the project validates that what was built matches the approved requirements baseline. Every requirement in the traceability matrix must reach a verified status or an approved deviation.
- **Stakeholders:** business users join scenario design and review results, so that UAT confirms value rather than discovering basic defects.
- **Schedule and Monitoring:** progress is tracked daily with planned vs executed vs passed curves; deviations trigger corrective actions early, not at the gate.
- **Holistic view:** the system is tested together with data migration, operations, and the people who will run it, because release risk lives at those seams.

## 3. Entry Criteria

- Integration test (internal) and external integration test exit criteria are met; open defects are within agreed limits.
- Performance and security test results are available, or their schedules are aligned so the SIT build is the same release candidate.
- The SIT environment is built to production-equivalent configuration (topology, middleware versions, network, external connections or approved stubs).
- [System test plan](templates/system-test-plan.md) and [system test scenarios](templates/system-test-scenario.md) are reviewed and approved, including business user review.
- Test data is prepared: migrated data from the latest migration rehearsal plus masked or synthetic data for specific cases.
- Operations procedures (job schedules, monitoring, backup, failover, runbooks) are drafted for verification.

## 4. Inputs

| Input | Source |
|---|---|
| Requirements definition, use cases, non-functional requirements | Phase 02 |
| Requirements traceability matrix | Phase 02, maintained through all phases |
| Basic design (business flows, interfaces, batch schedule) | Phase 03 |
| Integration and external integration test reports | Phases 07, 08 |
| Performance and vulnerability assessment reports | Phases 09, 10 |
| Data migration plan and rehearsal results | Migration workstream |
| Draft operations design and runbooks | Phase 13 preparation |

## 5. Activities

```mermaid
flowchart TD
    A["Derive business scenarios from requirements and use cases"] --> B["Design scenarios with business users"]
    B --> C["Build production-like SIT environment"]
    C --> D["Load migrated data from rehearsal"]
    D --> E["Smoke test the environment"]
    E --> F["Execute functional E2E scenarios"]
    E --> G["Execute non-functional and operational tests"]
    F --> H["Log defects and track progress daily"]
    G --> H
    H --> I["Fix, deploy new build, regression test"]
    I --> J{"Exit criteria met?"}
    J -- "No" --> F
    J -- "Yes" --> K["Assess UAT readiness"]
    K --> L["System test report"]
    L --> M["Quality gate review"]
```

### 5.1 Test categories

| Category | What to confirm | Examples |
|---|---|---|
| End-to-end business scenarios | Business flows work across all subsystems and external systems with correct data hand-offs | Order to cash, procure to pay, month-end closing, annual processing |
| Calendar and cycle tests | Date-driven processing over daily, monthly, and yearly cycles | Month-end, fiscal year-end, leap year, holidays, time-zone changes |
| Data migration verification | Migrated data is complete, correct, and usable by business processes | Record counts, amount reconciliation, sample business transactions on migrated data |
| Availability and failover | Redundancy behaves as designed and recovery time meets the target | Node failure, DB failover, zone failure, external system outage |
| Backup and restore | Backups are taken and can be restored within RTO / RPO | Full restore, point-in-time recovery, single-record recovery |
| Batch window | Nightly / monthly batches complete within the window with production-scale data | Critical path, rerun after failure, dependency on external files |
| Operations procedures | Runbooks are correct and executable by the operations team | Start / stop, job rerun, monitoring alert response, account administration |
| Security and audit (functional) | Roles, permissions, and audit logs work across the business flow | Approval authority by role, audit trail of data changes |

### 5.2 UAT entry readiness

UAT should start only when the business can focus on fitness for purpose. Typical readiness conditions:

- All Critical and High defects in UAT-scope functions are closed.
- Scenario pass rate for UAT-scope functions is at least 95%.
- The UAT environment and data (migrated data from the latest rehearsal) are ready and verified.
- Known issues and workarounds are listed and shared with UAT participants.
- UAT participants have been trained and their schedule is secured.

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| System test plan | [system-test-plan.md](templates/system-test-plan.md) | Test lead |
| System test scenarios | [system-test-scenario.md](templates/system-test-scenario.md) | Testers with business users |
| System test report | [system-test-report.md](templates/system-test-report.md) | Test lead |
| Updated requirements traceability matrix | [requirements-traceability-matrix.md](../02-requirements/templates/requirements-traceability-matrix.md) | PMO / QA |
| Defect log | Per [defect management guideline](../../management/templates/defect-management-guideline.md) | Test lead |
| Review record | [review-checklist.md](checklists/review-checklist.md) | PMO / QA |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| System test plan | I | A | C | C | C | I | R | C | C |
| Scenario design | I | I | C | C | C | I | A/R | C | I |
| Environment build | I | C | I | I | A | C | I | R | C |
| Migration data load and verification | I | A | I | C | C | R | R | C | I |
| Functional E2E execution | I | I | I | C | I | C | A/R | I | I |
| Non-functional and operational tests | I | I | I | I | A | C | R | R | C |
| Defect fixing | I | I | I | I | A | R | C | C | I |
| Progress tracking and reporting | I | A | R | I | I | I | R | I | I |
| UAT readiness assessment | C | A | R | C | C | I | R | C | I |
| Quality gate decision | A | R | R | C | C | I | C | C | C |

## 8. Reviews and Quality Gate (exit criteria)

- The test plan and scenarios are reviewed with the [review checklist](checklists/review-checklist.md), following the [review process](../../docs/review-process.md). Gate decisions use the [phase gate checklist](../../management/checklists/phase-gate-checklist.md).
- Default exit criteria (tailor in the test plan):

| Criterion | Threshold |
|---|---|
| Scenario execution rate | 100% of planned scenarios executed |
| Scenario pass rate | ≥ 98% (all failures have an approved disposition) |
| Open Critical defects | 0 |
| Open High defects | 0, or workaround approved by business owner and fix scheduled before release |
| Open Medium defects | ≤ agreed number (e.g. 10), each with a fix plan |
| Requirements coverage | 100% of requirements verified or deviation approved |
| Defect trend | New defects per day converging for the last 5 business days |
| Migration rehearsal | Reconciliation results within tolerance; elapsed time fits the cutover window |
| Non-functional | Failover, restore, and batch window targets met with evidence |

## 9. Metrics

| Metric | Definition | Use |
|---|---|---|
| Planned vs executed vs passed | Cumulative counts of scenarios per day against plan | Detect schedule slippage and quality issues early |
| Pass rate | Passed / executed | Quality of the build |
| Blocked rate | Blocked / planned remaining | Environment or dependency problems |
| Defect arrival and closure | New vs closed defects per day, by severity | Convergence judgement |
| Defect density | Defects / scenario or / function point | Compare with organizational baseline |
| Reopen rate | Reopened defects / closed defects | Fix quality |
| Requirements coverage | Requirements with passed tests / total requirements | Scope validation |

```mermaid
xychart-beta
    title "SIT progress (example, cumulative scenarios)"
    x-axis ["W1", "W2", "W3", "W4", "W5", "W6"]
    y-axis "Scenarios" 0 --> 200
    line [30, 70, 110, 150, 180, 200]
    line [25, 60, 95, 140, 175, 200]
    line [20, 50, 85, 128, 168, 196]
```

> Lines from top to bottom: planned, executed, passed. A widening gap between executed and passed signals a quality problem; between planned and executed, a schedule or environment problem.

## 10. Common Pitfalls

- Re-running integration test cases instead of designing business scenarios; the result looks green but business flows are never proven.
- Using a SIT environment that differs from production (single node, no load balancer, stubs everywhere), so failover and batch tests are meaningless.
- Testing with clean synthetic data only, then discovering in UAT that migrated data breaks processing.
- Treating the backup job "success" as proof of recoverability without performing a restore.
- Letting operations see the runbooks for the first time at release.
- Starting UAT on schedule despite unmet readiness criteria, which turns UAT into a second SIT.
- Reporting only pass rate, hiding a large number of blocked or not-yet-run scenarios.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Small system, single team | Merge SIT and UAT with business users executing key scenarios; keep failover and restore tests. |
| Large program with many subsystems | Run SIT in cycles (e.g. Cycle 1 core flows, Cycle 2 full scope, Cycle 3 regression with final migration rehearsal). |
| Agile delivery | Automate E2E scenarios in the pipeline; run a hardening SIT before major releases focusing on operations and migration. |
| No data migration | Remove migration verification; strengthen initial data setup tests. |
| SaaS / package | Focus on configuration, integrations, and business scenarios; rely on vendor evidence for platform availability. |

See [tailoring](../../docs/tailoring.md) for general rules.

## 12. References

- ISO/IEC/IEEE 29119 (software testing) series
- ISO/IEC 25010 (product quality model)
- IPA 共通フレーム (SLCP-JCF): system integration test and qualification test processes
- IPA 非機能要求グレード: availability, operability, and migration items
- ITIL 4: service validation and testing practice
- [Glossary](../../docs/glossary.md), [PMBOK mapping](../../docs/pmbok-mapping.md)

---

[← Previous phase](../10-security-test/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase →](../12-release/README.md)
