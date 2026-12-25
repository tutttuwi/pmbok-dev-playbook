# Phase 04: Detailed Design

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Detailed Design turns the external view fixed in [Basic Design](../03-basic-design/README.md) into an internal design that developers can implement without guessing. It defines modules, classes, internal API behavior, physical database objects, and batch jobs, and it is the baseline against which the [Integration Test (internal)](../07-integration-test/README.md) is designed (V-model pair).

The phase is complete when every function in the basic design has an implementable design, the design is traceable to requirements, and the team agrees that the remaining technical risk is acceptable for implementation.

> In agile or iterative delivery, Detailed Design is not a big up-front phase. It is done "just in time" per feature or sprint, but the same review perspectives apply before code is merged.

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Planning, Executing, Monitoring and Controlling |
| Performance domains (8th) | Scope, Schedule, Resources, Risk, Governance |
| Knowledge areas (6th) | Scope, Quality, Integration, Risk, Resource |
| Principles most relevant | Embed quality into processes and deliverables; Adopt a holistic view |

- **Scope**: the detailed design is the last point where the WBS work packages can be estimated bottom-up with confidence. Re-baseline estimates if the design reveals more work.
- **Quality**: design reviews are the cheapest point to remove defects before code exists. Track review defects as a quality metric, not as a blame list.
- **Risk**: technical spikes (proof of concept) are used to retire high technical risks such as unproven libraries, performance hot spots, or data migration complexity.
- **Governance**: changes to the basic design discovered here go through [change control](../../management/templates/change-request.md), not silent edits.

## 3. Entry Criteria

- Basic design documents are approved, including architecture, screen, interface, logical data model, and network design.
- Architecture decisions that constrain the internal design are recorded as ADRs.
- Development standards (language, frameworks, coding conventions) are decided or drafted.
- The integration test strategy is known at a high level (what will be integrated, in which order).

## 4. Inputs

| Input | Source |
|---|---|
| Basic design document, screen and interface specifications | [Phase 03](../03-basic-design/README.md) |
| Logical data model | [Phase 03](../03-basic-design/README.md) |
| Network design | [Phase 03](../03-basic-design/README.md) |
| Architecture decision records | [Phase 03](../03-basic-design/README.md) |
| Requirements traceability matrix | [Phase 02](../02-requirements/README.md) |
| Non-functional requirements | [Phase 02](../02-requirements/README.md) |
| Risk register and issue log | [Risk register](../../management/templates/risk-register.md), [Issue log](../../management/templates/issue-log.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Plan detailed design<br/>(scope, owners, review schedule)"] --> B["Decompose into modules<br/>and components"]
    B --> C["Design classes, sequences,<br/>and internal logic"]
    B --> D["Specify APIs<br/>(OpenAPI as source of truth)"]
    B --> E["Design physical database<br/>(tables, indexes, partitions)"]
    B --> F["Design batch jobs<br/>(flow, schedule, restart)"]
    C --> G["Technical spikes for<br/>high-risk areas"]
    D --> G
    E --> G
    F --> G
    G --> H["Update traceability<br/>(requirement to design)"]
    H --> I["Peer review and<br/>design inspection"]
    I -->|"Defects found"| C
    I -->|"Approved"| J["Draft integration test<br/>conditions"]
    J --> K["Phase gate review"]
```

1. **Plan the work.** Split the design by subsystem or feature, assign owners, and schedule reviews. Keep each design unit small enough to review in 60-90 minutes.
2. **Module decomposition.** Define package/module boundaries, dependencies, and the layering rule (for example: presentation, application, domain, infrastructure). Forbid cyclic dependencies.
3. **Internal logic.** Describe classes, responsibilities, sequences, state transitions, and algorithms. Use pseudo-code only where logic is non-trivial.
4. **API specification.** Write the OpenAPI (or equivalent IDL) file first and generate documentation from it. Fix error models, pagination, idempotency, and versioning.
5. **Physical database design.** Map the logical model to tables, data types, constraints, indexes, partitioning, and the migration strategy.
6. **Batch job design.** Define job nets, schedules, dependencies, restart and rerun rules, and idempotency.
7. **Technical spikes.** Time-box proofs of concept for areas with high uncertainty. Record outcomes as ADRs.
8. **Traceability.** Link every design element to the basic design and requirements in the traceability matrix.
9. **Review.** Run peer reviews and a formal inspection for critical components. Use the [review checklist](checklists/review-checklist.md).
10. **Integration test conditions.** Derive internal interfaces and integration order that the integration test plan will use.

## 6. Deliverables

| Deliverable | Template | Owner | Notes |
|---|---|---|---|
| Detailed design document | [detailed-design-document.md](templates/detailed-design-document.md) | Tech Lead | One per subsystem or component |
| API specification | [api-specification.md](templates/api-specification.md) | Tech Lead / Developers | OpenAPI file is the source of truth |
| Physical database design | [physical-database-design.md](templates/physical-database-design.md) | DBA / Architect | Includes migration strategy |
| Batch job design | [batch-job-design.md](templates/batch-job-design.md) | Developers | One per job net |
| Updated traceability matrix | [requirements-traceability-matrix.md](../02-requirements/templates/requirements-traceability-matrix.md) | PM / Tech Lead | Design columns filled |
| Review record | [review-checklist.md](checklists/review-checklist.md) | PMO/QA | One per review session |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| Plan detailed design | I | A | C | I | R | C | I | I | I |
| Module and class design | | I | I | | A | R | I | | C |
| API specification | | I | I | C | A | R | C | I | C |
| Physical database design | | I | I | | A | R | I | C | C |
| Batch job design | | I | I | C | A | R | I | C | I |
| Technical spikes | | I | | | A | R | | C | C |
| Design review | | I | R | | A | R | C | C | C |
| Phase gate approval | C | A | R | I | R | I | I | I | I |

## 8. Reviews and Quality Gate

Reviews follow the [review process](../../docs/review-process.md). Critical components (payments, authentication, data migration, high-volume batches) receive a formal inspection; other components receive a peer review.

Exit criteria:

- [ ] All design documents are approved, and Must items in the [review checklist](checklists/review-checklist.md) are OK or N/A with a reason.
- [ ] Every function in the basic design maps to at least one design element (traceability 100%).
- [ ] OpenAPI files validate with a linter and are stored in the repository.
- [ ] DDL and migration scripts are reviewed and runnable on a clean database.
- [ ] Open review defects of severity High or above are zero.
- [ ] High technical risks are either retired by spikes or accepted in the [risk register](../../management/templates/risk-register.md).
- [ ] Re-estimated effort for implementation and testing is reflected in the schedule.
- [ ] The gate decision is recorded in the [phase gate review record](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Formula | Example target |
|---|---|---|
| Design review defect density | Review defects / design pages (or / KLOC planned) | 0.5-1.5 per page; investigate outliers |
| Review coverage | Reviewed design units / total design units | 100% |
| Review effort ratio | Review hours / design authoring hours | 15-25% |
| Traceability coverage | Basic design items with detailed design / total items | 100% |
| Design change rate after approval | Changed design units / approved design units | < 10% per month |
| Spike closure rate | Closed spikes / planned spikes | 100% before gate |

> Very low defect density usually means the review was shallow, not that the design is perfect. Compare against your organization's historical baseline.

## 10. Common Pitfalls

- **Designing in code comments only.** Cross-cutting decisions (transactions, error handling, retries) get lost. Write them once in the design document.
- **API documentation drifting from the implementation.** Avoid hand-written API tables that duplicate the OpenAPI file. Generate them.
- **Indexes decided by intuition.** Derive indexes from the actual query patterns and expected volumes in the non-functional requirements.
- **Ignoring restartability of batches.** A batch that cannot be rerun safely turns a minor incident into a data repair project.
- **Over-design.** Do not design every getter. Focus effort on complex logic, shared components, and interfaces between teams.
- **Basic design changes made silently.** Any change visible to users or external systems must go back through change control.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Small team, single service | Merge the detailed design into the repository (`docs/` folder, ADRs, OpenAPI) and skip a separate document. |
| Agile / Scrum | Design per user story during refinement; enforce the checklist in the pull request template. |
| Package or SaaS customization | Replace class design with configuration design and add-on design; keep the API and data sections. |
| Regulated domain | Keep formal inspections, signed approvals, and full traceability for audit. |
| Outsourced development | Make the detailed design a contractual deliverable with explicit acceptance criteria. |

See [tailoring guidance](../../docs/tailoring.md) for general rules.

## 12. References

- IEEE 1016 (Software Design Descriptions) — viewpoints for design documentation
- ISO/IEC 25010 — quality characteristics to verify in the design (maintainability, performance efficiency, security)
- IPA Common Frame (SLCP-JCF) — software detailed design process
- OpenAPI Specification — API description format
- C4 model — component and code level diagrams
- [PMBOK mapping](../../docs/pmbok-mapping.md), [Glossary](../../docs/glossary.md)

---

[← Previous phase: Basic Design](../03-basic-design/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase: Implementation →](../05-implementation/README.md)
