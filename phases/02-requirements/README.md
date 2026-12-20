# Phase 02: Requirements Analysis and Definition

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Elicit, analyze, and agree on what the system must do (functional requirements) and how well it must do it (non-functional requirements), and establish a **requirements baseline** that the business owner approves.

The requirements baseline is the contract between the business and the delivery team. It is the basis for design, estimation, the scope baseline, and acceptance. In the V-model, this phase pairs with [Phase 11: System Integration Test](../11-system-integration-test/README.md): every requirement defined here must be verifiable there.

Key questions answered in this phase:

- Which business processes change, and how will users work with the new system (to-be)?
- What functions, data, and external interfaces are required, and at what priority?
- What quality levels are required (availability, performance, security, operability, migration)?
- How will each requirement be verified and accepted?
- Is the scope still consistent with the business case and the budget?

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Planning (with Monitoring and Controlling of scope) |
| Performance domains (8th) | Scope, Stakeholders, Schedule, Finance, Risk |
| Knowledge areas (6th) | Scope, Stakeholder, Quality, Communications, Integration |
| Principles most relevant | Focus on value; Embed quality into processes and deliverables; Build an empowered culture |

- **Scope**: collect requirements, define scope, and create the scope baseline (scope statement + WBS + WBS dictionary) from the approved requirements.
- **Stakeholders**: plan elicitation so that every user group, Ops, Security, and external partners are heard; record decisions and owners.
- **Embed quality**: define acceptance criteria and non-functional targets now, so that quality is designed in rather than tested in.
- **Finance and Schedule**: re-estimate with the definitive requirements and re-validate the business case before committing to design.

## 3. Entry Criteria

- The [project charter](../01-concept/templates/project-charter.md) is approved and the PM is appointed.
- Business subject-matter experts (SMEs) and user representatives are assigned with agreed availability.
- The [project management plan](../../management/templates/project-management-plan.md) (at least the requirements and change management parts) is drafted.

## 4. Inputs

| Input | Source | Notes |
|---|---|---|
| Project charter, business case | Phase 01 | Objectives, high-level requirements, constraints |
| Stakeholder register | Management | Basis for the elicitation plan |
| Current business procedures, forms, reports | Business owner | As-is analysis |
| Existing system documentation and data | IT / Ops | Interfaces, data volumes, pain points |
| Laws, regulations, internal policies | Legal / Compliance / Security | Mandatory requirements |
| Enterprise non-functional standards | Architecture / Ops | Default service levels, security baseline |

## 5. Activities

```mermaid
flowchart TD
    A["Plan elicitation"] --> B["Analyze as-is business"]
    B --> C["Elicit requirements: interviews, workshops, observation"]
    C --> D["Model to-be business flow"]
    D --> E["Define functional requirements and use cases"]
    D --> F["Define non-functional requirements"]
    E --> G["Prioritize (MoSCoW) and resolve conflicts"]
    F --> G
    G --> H["Validate with prototypes and walkthroughs"]
    H --> I["Build traceability matrix"]
    I --> J["Re-estimate and re-validate business case"]
    J --> K{"Requirements review and gate"}
    K -- "Rework" --> C
    K -- "Approved" --> L["Requirements baseline under change control"]
```

| # | Activity | Description |
|---|---|---|
| 1 | Plan elicitation | Decide techniques (interview, workshop, observation, document analysis, prototype), participants, and schedule per stakeholder group. |
| 2 | As-is analysis | Map current business flows and pain points; quantify volumes (transactions/day, users, data size). |
| 3 | To-be modeling | Draw the future business flow (e.g. swimlane flowchart) and identify which steps the system supports. |
| 4 | Functional requirements | Write requirements in the [requirements definition](templates/requirements-definition.md); detail key interactions as [use cases](templates/use-case-specification.md). |
| 5 | Non-functional requirements | Define measurable targets in the [non-functional requirements](templates/non-functional-requirements.md) using ISO/IEC 25010 and the IPA non-functional requirements grade. |
| 6 | Prioritize | Use MoSCoW; resolve conflicts between stakeholders and escalate open decisions via the [issue log](../../management/templates/issue-log.md). |
| 7 | Validate | Walk through use cases and low-fidelity prototypes with users; confirm acceptance criteria. |
| 8 | Traceability | Link objectives → requirements → (later) design and tests in the [traceability matrix](templates/requirements-traceability-matrix.md). |
| 9 | Re-estimate | Re-estimate effort and cost; update the business case and schedule; confirm with the sponsor. |
| 10 | Baseline | After approval, put the requirements under change control using the [change request](../../management/templates/change-request.md) process. |

## 6. Deliverables

| Deliverable | Template | Approver |
|---|---|---|
| Requirements definition | [requirements-definition.md](templates/requirements-definition.md) | Business owner |
| Non-functional requirements | [non-functional-requirements.md](templates/non-functional-requirements.md) | Business owner, Ops, Security |
| Use case specifications | [use-case-specification.md](templates/use-case-specification.md) | Business owner |
| Requirements traceability matrix | [requirements-traceability-matrix.md](templates/requirements-traceability-matrix.md) | PM |
| Updated WBS and schedule | [wbs.md](../../management/templates/wbs.md), [schedule.md](../../management/templates/schedule.md) | PM |
| Review checklist record | [review-checklist.md](checklists/review-checklist.md) | PMO/QA |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|
| Elicitation plan | I | A | C | C | R | I | I | I |
| As-is / to-be business flow | I | A | I | R | C | I | C | I |
| Functional requirements | I | A | C | R | R | C | I | C |
| Non-functional requirements | I | A | C | C | R | C | R | R |
| Prioritization | C | A | I | R | C | I | C | C |
| Traceability matrix | I | A | C | I | R | R | I | I |
| Requirements approval | C | R | C | A | C | I | C | C |

## 8. Reviews and Quality Gate

Review deliverables with the [requirements review checklist](checklists/review-checklist.md), following the [review process](../../docs/review-process.md). Hold at least one walkthrough with users and one formal review before the gate. Record the gate in the [phase-gate review record](../../management/templates/phase-gate-review-record.md).

Exit criteria:

- [ ] The requirements definition and non-functional requirements are approved by the business owner; Ops and Security have signed off on their parts.
- [ ] Every requirement has an ID, priority, source, owner, and acceptance criterion.
- [ ] Non-functional requirements have measurable target values (no "fast", "secure", "user-friendly" without numbers).
- [ ] The traceability matrix links every requirement to a business objective; no orphan requirements.
- [ ] Open issues are either closed or have an owner and a due date that does not block basic design.
- [ ] The business case and schedule were re-validated with the sponsor.
- [ ] The requirements baseline is placed under change control.

## 9. Metrics

| Metric | Definition | Typical target |
|---|---|---|
| Requirements volatility | Changed + added + deleted requirements / baselined requirements per month | < 5% per month after baseline |
| Ambiguity rate | Requirements flagged as ambiguous in review / total requirements | < 2% at gate |
| Acceptance criteria coverage | Requirements with acceptance criteria / total | 100% of Must |
| NFR quantification rate | NFR items with measurable targets / total NFR items | 100% |
| Review defect density | Defects found per 10 pages (or per 50 requirements) | Track trend; compare with history |
| Open TBDs | Requirements still marked TBD | 0 Must items at gate |

## 10. Common Pitfalls

- **Writing solutions instead of needs**: "a dropdown with 10 items" belongs to design; capture the underlying need.
- **Neglecting non-functional requirements**: NFRs defined late cause architecture rework and failed performance tests.
- **No representative users**: only managers are interviewed, so actual operational exceptions are missed.
- **Everything is Must**: without real prioritization, the team cannot make trade-offs when the schedule is tight.
- **Vague acceptance criteria**: requirements that cannot be tested resurface as disputes during acceptance.
- **Ignoring migration and operations**: data migration, batch windows, and support processes are not defined.
- **Uncontrolled change after baseline**: informal requests bypass change control and erode the budget.

## 11. Tailoring

| Context | Tailoring |
|---|---|
| Agile / iterative | Maintain a product backlog of user stories with acceptance criteria instead of a full requirements document; still baseline NFRs and constraints up front and keep traceability at epic level. |
| Package / SaaS adoption | Run a fit-gap analysis against the product's standard functions; requirements focus on gaps, configuration, and interfaces. |
| Small project | Combine functional and non-functional requirements in one document; use cases only for complex flows. |
| Regulated domain | Add regulatory requirement mapping and formal sign-off by compliance; keep stricter traceability. |

See [tailoring guide](../../docs/tailoring.md) for general rules.

## 12. References

- PMBOK Guide 8th edition: Scope and Stakeholders performance domains
- ISO/IEC/IEEE 29148 (requirements engineering)
- ISO/IEC 25010 (product quality model)
- IPA non-functional requirements grade (非機能要求グレード)
- IPA Common Frame (SLCP-JCF): requirements definition process
- [Lifecycle overview](../../docs/lifecycle.md), [Glossary](../../docs/glossary.md)

---

[← Previous: 01 Concept and Initiation](../01-concept/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next: 03 Basic Design →](../03-basic-design/README.md)
