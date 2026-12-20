# Phase 07: Integration Test (Internal)

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Verify that components, modules, and services **inside the system boundary** work together as specified in the detailed design. Unit tests proved each part in isolation; this phase proves the seams between them: calls, messages, shared data, transactions, and error propagation.

Integration test is the V-model counterpart of [Detailed Design](../04-detailed-design/README.md). Every internal interface, module interaction, and cross-component data flow defined there must be exercised at least once.

Out of scope: connections to external systems or other organizations' subsystems (see [External Integration Test](../08-external-integration-test/README.md)) and end-to-end business scenarios (see [System Integration Test](../11-system-integration-test/README.md)).

## 2. PMBOK Alignment

| Aspect | Alignment |
|---|---|
| Focus area(s) | Executing, Monitoring and Controlling |
| Performance domains (8th) | Scope, Schedule, Resources, Risk |
| Knowledge areas (6th) | Quality, Schedule, Resource, Risk, Integration |
| Principles most relevant | Embed quality into processes and deliverables; Adopt a holistic view |

- **Quality (6th) / Embed quality:** Integration order, entry criteria, and defect convergence analysis are quality controls, not paperwork. Decide them before testing starts.
- **Schedule:** Integration is where late components block others. Plan the integration order against the build schedule and track stub replacement as schedule milestones.
- **Risk:** Interfaces with high change frequency or complex transactions are risk hot spots. Test them first and record findings in the [risk register](../../management/templates/risk-register.md).
- **Monitoring and Controlling:** Use the reliability growth curve to judge whether quality is converging, instead of relying only on "all cases executed".

## 3. Entry Criteria

- Unit test exit criteria met for every component in the integration scope (see [Unit Test](../06-unit-test/README.md)).
- Detailed design (module interfaces, API specs, DB design) is baselined; open changes are tracked as change requests.
- Integration test plan and specification reviewed and approved.
- Integration environment built from the same IaC / build pipeline used for later environments.
- Test data sets prepared and loadable on demand; stubs and drivers for unfinished components available.
- Defect management workflow (tool, severity definitions, triage cadence) agreed.

## 4. Inputs

| Input | Source |
|---|---|
| Detailed design document, API specification, physical DB design, batch job design | [Phase 04](../04-detailed-design/README.md) |
| Built and unit-tested components, unit test reports | [Phase 05](../05-implementation/README.md), [Phase 06](../06-unit-test/README.md) |
| Requirements traceability matrix | [Phase 02](../02-requirements/templates/requirements-traceability-matrix.md) |
| Quality management plan, defect management guideline | [Management](../../management/templates/quality-management-plan.md), [Defect guideline](../../management/templates/defect-management-guideline.md) |
| Project schedule and WBS | [Schedule](../../management/templates/schedule.md), [WBS](../../management/templates/wbs.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Define integration strategy<br/>(order, stubs, drivers)"] --> B["Write integration test plan"]
    B --> C["Design test cases<br/>(interface matrix)"]
    C --> D["Prepare test data and environment"]
    D --> E{"Entry criteria met?"}
    E -- "No" --> D
    E -- "Yes" --> F["Execute integration increment"]
    F --> G["Log and triage defects"]
    G --> H["Fix, retest, regression"]
    H --> I{"Next increment?"}
    I -- "Yes" --> F
    I -- "No" --> J["Analyze defect convergence"]
    J --> K["Write integration test report"]
    K --> L["Quality gate review"]
```

1. **Define the integration strategy.** Choose an incremental approach and document why:
   - *Top-down:* start from entry points (UI, API gateway), replace lower layers with stubs. Exposes control-flow and design defects early.
   - *Bottom-up:* start from data-access and domain services, drive them with drivers. Good when lower layers are complex or reused.
   - *Sandwich (hybrid):* top-down for UI/orchestration, bottom-up for core services, meeting at the service layer. Common for layered business systems.
   - *Big-bang:* avoid except for very small systems; defect localization becomes expensive.
2. **Build an interface matrix.** List every caller/callee pair, message, shared table, and event from the detailed design. Each row becomes at least one test case.
3. **Use contract tests where services evolve independently.** Consumer-driven contract tests (for example with Pact or Spring Cloud Contract, as examples only) keep stubs honest and run in CI.
4. **Prepare test data.** Define data sets per scenario, make them reproducible (seed scripts, snapshots), and mask any data derived from production.
5. **Execute by increment.** After each increment, run the regression suite of previous increments. Replace stubs with real components as they become ready and record the replacement.
6. **Triage defects daily.** Classify by severity and root-cause phase (design, implementation, test, environment) to detect upstream quality problems.
7. **Analyze convergence.** Plot cumulative defects found against cumulative test cases executed (reliability growth curve). A curve that flattens indicates convergence; a curve that keeps rising late indicates latent defects.
8. **Report and pass the gate.**

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| Integration test plan | [integration-test-plan.md](templates/integration-test-plan.md) | Test lead |
| Integration test specification | [integration-test-specification.md](templates/integration-test-specification.md) | Testers |
| Integration test report | [integration-test-report.md](templates/integration-test-report.md) | Test lead |
| Defect records | [defect-management-guideline.md](../../management/templates/defect-management-guideline.md) | Testers / Developers |
| Review checklist record | [review-checklist.md](checklists/review-checklist.md) | PMO / QA |

## 7. Roles and Responsibilities (RACI)

| Activity | PM | PMO/QA | Architect / Tech Lead | Developers | Testers | Ops |
|---|---|---|---|---|---|---|
| Define integration strategy | A | C | R | C | R | I |
| Write test plan | A | C | C | I | R | I |
| Design test cases | I | C | C | C | R/A | I |
| Build environment and test data | I | I | A | R | R | C |
| Execute tests | I | I | C | C | R/A | I |
| Fix defects | I | I | A | R | C | I |
| Defect convergence analysis | A | R | C | I | R | I |
| Quality gate review | A | R | C | I | C | I |

> R = Responsible, A = Accountable, C = Consulted, I = Informed. The test lead is part of "Testers".

## 8. Reviews and Quality Gate (Exit Criteria)

Reviews follow the [review process](../../docs/review-process.md). Use the [review checklist](checklists/review-checklist.md) for the plan, the specification, and the report.

Exit criteria (adjust thresholds in the quality management plan):

- 100% of planned integration test cases executed; pass rate ≥ 98% with every failure linked to a defect.
- No open Critical or High defects; Medium defects have an approved disposition and target date.
- All stubs and drivers replaced by real components (or exceptions approved and carried to the next phase).
- Reliability growth curve shows convergence (for example, no new High defects in the last 20% of executed cases).
- Every interface in the interface matrix covered; traceability to detailed design updated.
- Integration test report approved; gate decision recorded in a [phase gate review record](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Definition | Typical use |
|---|---|---|
| Interface coverage | Interfaces tested / interfaces in matrix | Completeness of design verification |
| Test progress | Executed and passed cases vs. plan (daily) | Schedule control |
| Defect density | Defects / KLOC or / function points in scope | Compare with organizational baseline |
| Defect convergence | Slope of cumulative defects over executed cases | Quality judgment for exit |
| Root-cause phase ratio | Share of defects injected in design vs. implementation | Feedback to upstream phases |
| Defect fix lead time | Median time from open to verified | Team capacity and bottlenecks |
| Stub replacement rate | Real components integrated / planned | Integration progress |

## 10. Common Pitfalls

- **Big-bang integration by default.** Everything is wired at once and failures cannot be localized. Plan increments explicitly.
- **Stubs that lie.** Hand-written stubs drift from the real interface. Use contract tests or generate stubs from the API specification.
- **Shared, mutable test data.** Testers overwrite each other's data and results become irreproducible. Isolate data per tester or per run.
- **Counting cases, not convergence.** "All cases passed" while defects are still being found at a constant rate is not quality.
- **Retesting only the fix.** Without regression of earlier increments, fixes break other seams.
- **Environment defects logged as product defects.** Classify environment and data issues separately so that the defect metrics stay meaningful.

## 11. Tailoring

| Context | Tailoring |
|---|---|
| Small team / single deployable | Merge integration test into the CI pipeline; a lightweight plan section in the unit test plan may suffice. |
| Microservices | Emphasize consumer-driven contract tests and per-service integration in CI; keep a short cross-service integration cycle. |
| Agile / iterative | Integrate continuously each sprint; produce one cumulative report per release instead of per increment. |
| Regulated / mission-critical | Keep formal specifications, signed execution evidence, and independent QA review of the report. |

See [tailoring](../../docs/tailoring.md) for general rules.

## 12. References

- ISO/IEC/IEEE 29119 (software testing: processes, documentation, techniques)
- IPA Common Frame (SLCP-JCF) — software integration and software qualification testing processes
- PMBOK Guide 8th edition — Quality concepts within the performance domains; 6th edition Quality Management knowledge area
- [Lifecycle overview](../../docs/lifecycle.md), [PMBOK mapping](../../docs/pmbok-mapping.md), [Glossary](../../docs/glossary.md)

---

[← Previous phase](../06-unit-test/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase →](../08-external-integration-test/README.md)
