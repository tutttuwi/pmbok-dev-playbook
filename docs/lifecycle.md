# Lifecycle Overview

[English](lifecycle.md) | [日本語](lifecycle.ja.md)

This document shows how the 13 phases of the playbook connect: the overall flow, the V-model pairs between design and test, the phase gates, and which deliverables each phase produces and consumes.

## 1. Phase Flow

```mermaid
flowchart TB
    subgraph INIT["Initiating"]
        P01["01 Concept and Initiation"]
    end
    subgraph DEF["Planning and Definition"]
        P02["02 Requirements Analysis and Definition"]
        P03["03 Basic Design"]
        P04["04 Detailed Design"]
    end
    subgraph BUILD["Build"]
        P05["05 Implementation"]
        P06["06 Unit Test"]
    end
    subgraph TEST["Verification and Validation"]
        P07["07 Integration Test"]
        P08["08 External Integration Test"]
        P09["09 Performance Test"]
        P10["10 Security Test"]
        P11["11 System Integration Test"]
    end
    subgraph TRANS["Transition"]
        P12["12 Release"]
    end
    subgraph RUN["Run"]
        P13["13 Operations"]
    end
    P01 --> P02 --> P03 --> P04 --> P05 --> P06 --> P07 --> P08
    P08 --> P09 --> P10 --> P11 --> P12 --> P13
    P13 -. "feedback and enhancement requests" .-> P01
```

Performance and security testing are shown as separate phases because they need their own plans, environments, and specialists. In practice they often overlap with external integration and system integration testing; see [Tailoring](tailoring.md).

## 2. V-Model

Each design phase defines what a corresponding test phase verifies. Test planning starts as soon as the paired design document is baselined — not after implementation.

```mermaid
flowchart LR
    subgraph LEFT["Definition and Design"]
        direction TB
        L02["02 Requirements"]
        L03["03 Basic Design"]
        L04["04 Detailed Design"]
        L05["05 Implementation"]
        L02 --> L03 --> L04 --> L05
    end
    subgraph RIGHT["Verification and Validation"]
        direction TB
        R06["06 Unit Test"]
        R07["07 Integration Test"]
        R08["08 External Integration Test"]
        R0910["09 Performance / 10 Security"]
        R11["11 System Integration Test"]
        R06 --> R07 --> R08 --> R0910 --> R11
    end
    L05 -. "verifies code" .- R06
    L04 -. "verifies module design" .- R07
    L03 -. "verifies external design" .- R08
    L02 -. "verifies non-functional reqs" .- R0910
    L02 -. "validates requirements" .- R11
```

| Design / build phase | Verified by | Test basis |
|---|---|---|
| 02 Requirements | 11 System Integration Test | Functional requirements, business scenarios, use cases |
| 02 Requirements (non-functional) | 09 Performance Test, 10 Security Test | Non-functional requirements, SLOs, security requirements |
| 03 Basic Design | 08 External Integration Test | Interface specification, screen specification, network design, architecture |
| 04 Detailed Design | 07 Integration Test | Module design, API specification, sequence diagrams |
| 05 Implementation | 06 Unit Test | Source code, detailed design of each unit |

## 3. Phase Gates

A phase gate is a go / no-go decision taken by the sponsor or steering committee, based on reviewed deliverables and the current risk position. Use the [phase gate checklist](../management/checklists/phase-gate-checklist.md) and record the decision with the [phase gate review record](../management/templates/phase-gate-review-record.md).

| Gate | Timing | Decision | Key evidence |
|---|---|---|---|
| G0 | End of 01 Concept | Approve the project and the budget for definition | Business case, project charter |
| G1 | End of 02 Requirements | Baseline scope; approve the estimate for design and build | Requirements definition, NFR, RTM, updated plan |
| G2 | End of 03–04 Design | Baseline design; start build | Basic / detailed design, ADRs, test plans |
| G3 | End of 05–06 Build | Code complete; start integration | Unit test report, code review results, static analysis |
| G4 | End of 07–11 Test | Quality is sufficient for release | Test reports, defect convergence, vulnerability status, performance results |
| G5 | Before go-live in 12 Release | Go / No-Go for production | Go-live checklist, runbook rehearsal, operations handover |
| G6 | End of hypercare | Close the project; hand over to operations | Closure report, lessons learned, operations acceptance |

```mermaid
flowchart LR
    A["01 Concept"] --> G0{"G0"} --> B["02 Requirements"] --> G1{"G1"} --> C["03-04 Design"] --> G2{"G2"}
    G2 --> D["05-06 Build"] --> G3{"G3"} --> E["07-11 Test"] --> G4{"G4"} --> F["12 Release"] --> G5{"G5"}
    G5 --> H["Hypercare"] --> G6{"G6"} --> I["13 Operations"]
```

Possible gate outcomes:

| Outcome | Meaning |
|---|---|
| Go | All Must criteria met. Proceed. |
| Conditional go | Proceed, with listed conditions, owners, and due dates. Conditions are tracked in the issue log. |
| Hold | Rework is required; re-review before proceeding. |
| Stop | The business case no longer holds. Close or re-scope the project. |

## 4. Deliverables Matrix

`C` = created, `U` = updated, `R` = referenced (input).

| Deliverable | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Concept proposal / business case | C | R | | | | | | | | | | | R |
| Project charter | C | R | | | | | | | | | | R | |
| Project management plan, WBS, schedule | C | U | U | U | U | U | U | U | U | U | U | U | |
| Risk register, issue log | C | U | U | U | U | U | U | U | U | U | U | U | |
| Requirements definition, NFR | | C | R | R | | | | | R | R | R | | R |
| Traceability matrix | | C | U | U | U | U | U | U | U | U | U | R | |
| Basic design, network design, ADR, screen, interface, data model | | | C | R | R | | | R | R | R | R | | R |
| Detailed design, API, physical DB, batch | | | | C | R | R | R | | R | | | | R |
| Coding standards, workflow, environment | | | | | C | R | R | | | | | | |
| Unit test plan / spec / report | | | | | | C | | | | | | | |
| Integration test plan / spec / report | | | | C | | | C | | | | | | |
| External integration test plan / spec / report | | | C | | | | | C | | | | | |
| Performance test plan / scenario / report | | C | | | | | | | C | | | R | R |
| Threat model, security test plan / report | | | C | | | | | | | C | | R | R |
| System test plan / scenario / report | | C | | | | | | | | | C | R | |
| Release plan, runbook, release notes | | | | | | | | | | | U | C | R |
| Operations handover, operations design, SLOs | | R | C | | | | | | | | U | C | U |
| Lessons learned, closure report | | | | | | | | | | | | C | |

Test plans are drafted (`C`) early on the left side of the V and completed and executed on the right side.

## 5. Typical Effort Distribution

The ratios below are rough starting points for a new development project of medium size. Calibrate them with your organization's historical data.

| Phase group | Share of effort |
|---|---|
| Concept, requirements | 10–15% |
| Basic and detailed design | 20–25% |
| Implementation and unit test | 30–35% |
| Integration, external, performance, security, system tests | 20–25% |
| Release and hypercare | 5–10% |

## 6. Cross-Phase Processes

Some activities run continuously rather than in a phase:

| Process | Where it is described |
|---|---|
| Progress, risk, issue, and change control | [Project management](../management/README.md) |
| Reviews and inspections | [Review process](review-process.md) |
| Defect management | [Defect management guideline](../management/templates/defect-management-guideline.md) |
| Quality planning and measurement | [Quality management plan](../management/templates/quality-management-plan.md) |
| Configuration management and CI | [Development workflow](../phases/05-implementation/templates/development-workflow.md) |

---

[README](../README.md) | [PMBOK mapping →](pmbok-mapping.md)
