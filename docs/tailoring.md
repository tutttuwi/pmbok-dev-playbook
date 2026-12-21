# Tailoring Guide

[English](tailoring.md) | [日本語](tailoring.ja.md)

No project should use every template exactly as written. Tailoring — deliberately adapting the approach, governance, and deliverables to the context — is expected by PMBOK and is part of good project management. This guide explains how to tailor the playbook and how to record the decisions.

## 1. Tailoring Process

```mermaid
flowchart LR
    A["Assess context<br/>size, risk, criticality,<br/>contract, team"] --> B["Select life cycle<br/>predictive, hybrid, adaptive"]
    B --> C["Select phases, gates,<br/>and deliverables"]
    C --> D["Set formality<br/>review types, approvals"]
    D --> E["Record decisions in the<br/>project management plan"]
    E --> F["Review at each gate<br/>and retrospective"]
    F -. "adjust" .-> C
```

Record every tailoring decision, with its reason, in the "Tailoring decisions" section of the [project management plan](../management/templates/project-management-plan.md).

## 2. Context Factors

| Factor | Lighter process when… | Heavier process when… |
|---|---|---|
| Size | < 5 people, < 3 months | > 20 people, multiple teams or vendors |
| Criticality | Internal tool, easy rollback | Payments, health, safety, public infrastructure |
| Regulation | None | Financial, medical, personal data, public sector audit |
| Requirements stability | Exploratory, frequent change expected | Fixed by contract or regulation |
| Contract | Internal or time-and-materials | Fixed-price contract with acceptance |
| External dependencies | None | Many external systems, partner coordination |
| Team experience | Experienced, stable team | New domain, new technology, new team |

## 3. Life Cycle Options

| Life cycle | Description | How to use this playbook |
|---|---|---|
| Predictive (waterfall / V-model) | Phases run in sequence with gates | Use the phases as written |
| Iterative / incremental | Phases are repeated per release or increment | Run 02–11 per increment; keep 01, 12, 13 at the project level |
| Adaptive (agile, e.g. Scrum) | Short iterations deliver working software; scope evolves | Map phases to activities inside each sprint (see section 4); keep gates as release-level decisions |
| Hybrid | Predictive for requirements baseline, contracts, and external integration; agile for build and test | Common in Japanese SI: 01–03 predictive, 04–07 in sprints, 08–12 predictive |

```mermaid
flowchart LR
    subgraph PRED["Predictive"]
        A1["01-03<br/>Concept, Requirements,<br/>Basic Design"]
    end
    subgraph AGILE["Iterative build"]
        S1["Sprint 1<br/>04-07"] --> S2["Sprint 2<br/>04-07"] --> S3["Sprint N<br/>04-07"]
    end
    subgraph PRED2["Predictive"]
        B1["08-11<br/>External, Performance,<br/>Security, System tests"] --> B2["12 Release"]
    end
    A1 --> S1
    S3 --> B1
```

## 4. Mapping Phases to Agile Practices

| Playbook phase | Agile equivalent |
|---|---|
| 01 Concept | Product vision, lean canvas, initial product backlog, release roadmap |
| 02 Requirements | Product backlog refinement, user stories with acceptance criteria, NFRs as constraints in the Definition of Done |
| 03 Basic Design | Architecture runway, ADRs, sprint 0 |
| 04 Detailed Design | Just-in-time design during sprint planning and refinement |
| 05–06 Implementation, Unit Test | Development with TDD, pull request reviews, CI |
| 07 Integration Test | Automated integration tests in CI; sprint review demo |
| 08 External Integration Test | Integration sprint or hardening activities with partners |
| 09 Performance Test | Performance tests in the pipeline plus a dedicated load test before release |
| 10 Security Test | SAST/SCA in CI each sprint plus a penetration test before release |
| 11 System Integration Test | Release-level end-to-end testing and user acceptance |
| 12 Release | Release planning, continuous delivery, feature flags |
| 13 Operations | You-build-it-you-run-it, SLOs, postmortems feeding the backlog |

Keep the review checklists: use them as the basis for the Definition of Ready and the Definition of Done. The [agile edition](../agile/README.md) provides Scrum-specific templates and a sprint review checklist.

## 5. Deliverable Tailoring by Project Size

`●` = recommended, `○` = optional or merged into another document, `—` = usually not needed.

| Deliverable | Small | Medium | Large |
|---|---|---|---|
| Concept proposal / business case | ○ (one page) | ● | ● |
| Project charter | ● (short) | ● | ● |
| Requirements definition + NFR | ● (combined) | ● | ● |
| Use case specifications | ○ (user stories) | ● | ● |
| Traceability matrix | ○ | ● | ● |
| Basic design document | ● (combined with detailed) | ● | ● |
| ADRs | ● | ● | ● |
| Detailed design document | ○ (code + API spec) | ● | ● |
| Unit test specification | ○ (test code is the spec) | ○ | ● |
| Integration / system test plans | ● (one combined test plan) | ● | ● |
| External integration test | — (if no external systems) | ● | ● |
| Performance test | ○ | ● | ● |
| Security test | ● (automated scans at minimum) | ● | ● |
| Release runbook | ● | ● | ● |
| Operations design | ○ | ● | ● |
| Phase gates | G0, G1, G5 | G0–G6 | G0–G6 plus steering committee |

Never tailor away: a clear scope and acceptance criteria, risk management, security testing proportional to the data handled, a rollback plan, and an owner for operations.

## 6. Merging Test Phases

Six test phases are listed because each verifies something different. Small projects can merge them as long as the **test basis** remains covered:

| Merge | Condition |
|---|---|
| 06 + 07 in CI | High automated test coverage; integration tests run on every merge |
| 08 into 11 | Few external interfaces, and partner environments are available during system testing |
| 09 and 10 in parallel with 11 | Separate environments or time slots; results are reported separately |

## 7. Contract Considerations

| Contract type | Tailoring points |
|---|---|
| Fixed price (請負) | Baseline requirements formally at G1; strict change control; acceptance criteria and acceptance test defined in the contract |
| Time and materials / quasi-mandate (準委任) | Lighter scope baseline; emphasize progress transparency and value delivered each iteration |
| Multi-vendor | Clear interface ownership, integrated master schedule, shared defect management, joint external integration test plan |

Procurement-related risks (vendor delays, quality of delivered components, IP and licensing) belong in the [risk register](../management/templates/risk-register.md).

## 8. Recording Tailoring Decisions

| Item | Decision | Reason | Approved by |
|---|---|---|---|
| Life cycle | Hybrid: 01–03 predictive, 04–07 two-week sprints | Contract requires a requirements baseline; build benefits from fast feedback | Sponsor |
| Unit test specification | Replaced by test code and coverage report | Test code is reviewed in pull requests | PM, QA |
| External integration test | Merged into system integration test | Only one external interface | PM, Architect |

---

[← Review process](review-process.md) | [README](../README.md) | [Glossary →](glossary.md)
