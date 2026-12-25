# Phase 03: Basic Design

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Translate the approved requirements into an **external (high-level) design** of the system: what users see (screens, reports), how the system talks to the outside world (external interfaces), how it is structured (architecture), and what information it manages (logical data model).

Basic design is the last phase whose deliverables are reviewed and approved by the business owner. After this phase, design work becomes internal (detailed design). In the V-model, this phase pairs with [Phase 08: External Integration Test](../08-external-integration-test/README.md): every external interface and cross-subsystem behavior defined here is verified there.

Key questions answered in this phase:

- Which architecture satisfies the functional and non-functional requirements at acceptable cost and risk?
- How do users interact with the system (screen list, transitions, layout, messages)?
- What exactly is exchanged with each external system (protocol, format, timing, error handling)?
- What are the business entities and their relationships?
- Which significant design decisions were made, and why?

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Planning, Executing |
| Performance domains (8th) | Scope, Risk, Resources, Stakeholders, Governance |
| Knowledge areas (6th) | Scope, Quality, Risk, Procurement, Integration |
| Principles most relevant | Adopt a holistic view; Embed quality into processes and deliverables; Integrate sustainability |

- **Holistic view**: architecture decisions balance functionality, NFRs, operations, cost, and long-term maintainability across the whole system and its environment.
- **Risk**: technical risks (new technology, performance, integration) are reduced by spikes and prototypes before they reach implementation.
- **Resources and Procurement**: platform, middleware, and SaaS choices drive license and contract decisions; start procurement early.
- **Sustainability**: choose architectures that can be operated efficiently (right-sizing, scaling down non-production) and maintained over the system's lifetime.

## 3. Entry Criteria

- The requirements baseline (functional and non-functional) is approved and under change control.
- The traceability matrix lists all approved requirements.
- Architecture standards, security policy, and approved technology list are available.
- External system owners are identified and available for interface agreement.

## 4. Inputs

| Input | Source | Notes |
|---|---|---|
| Requirements definition, use cases | Phase 02 | Functional scope, business flows |
| Non-functional requirements | Phase 02 | Drives architecture |
| Traceability matrix | Phase 02 | Extended with design references |
| Enterprise architecture standards, technology list | Architecture team | Constraints on choices |
| External system specifications | External system owners | Existing API/file specifications |
| UI guidelines / design system | UX team | Consistency of screens |

## 5. Activities

```mermaid
flowchart TD
    A["Analyze requirements and NFRs"] --> B["Define architecture options"]
    B --> C["Spike / prototype for key risks"]
    C --> D["Decide architecture and record ADRs"]
    D --> E["Design screens and transitions"]
    D --> F["Design external interfaces"]
    D --> G["Design logical data model"]
    D --> H["Design batch, reports, notifications"]
    D --> N["Design network"]
    E --> I["Basic design document"]
    F --> I
    G --> I
    H --> I
    N --> I
    I --> J["Design security, operations, migration approach"]
    J --> K["Update traceability matrix"]
    K --> L{"Design review and gate"}
    L -- "Rework" --> D
    L -- "Approved" --> M["Design baseline; plan detailed design and EIT"]
```

| # | Activity | Description |
|---|---|---|
| 1 | Architecture options | Identify 2-3 candidate architectures; evaluate against NFRs, cost, skills, and operational fit. |
| 2 | Spikes / prototypes | Time-boxed experiments for the riskiest assumptions (e.g. ERP API latency, peak throughput). |
| 3 | Architecture decisions | Record each significant decision as an [architecture decision record](templates/architecture-decision-record.md). |
| 4 | Screen design | Produce the screen list, transition diagram, layouts, and item definitions in the [screen specification](templates/screen-specification.md); review with users. |
| 5 | Interface design | Agree on each external interface with the counterpart owner in the [interface specification](templates/interface-specification.md). |
| 6 | Logical data model | Model entities, attributes, relationships, and code values in the [data model](templates/data-model.md). |
| 7 | Cross-cutting design | Define authentication/authorization, logging, error handling, monitoring, backup, and migration approach in the [basic design document](templates/basic-design-document.md). |
| 8 | Network design | Draw the network diagrams, assign subnets, and list allowed communication flows in the [network design](templates/network-design.md). |
| 9 | Traceability | Add basic design references (SCR, IF, ENT, ADR) to the [traceability matrix](../02-requirements/templates/requirements-traceability-matrix.md). |
| 10 | Test planning | Start the external integration test plan and the system test plan based on the design. |

## 6. Deliverables

| Deliverable | Template | Approver |
|---|---|---|
| Basic design document | [basic-design-document.md](templates/basic-design-document.md) | Business owner, Architect |
| Architecture decision records | [architecture-decision-record.md](templates/architecture-decision-record.md) | Architect / Tech Lead |
| Screen specification | [screen-specification.md](templates/screen-specification.md) | Business owner |
| Interface specification | [interface-specification.md](templates/interface-specification.md) | Architect, counterpart system owner |
| Logical data model | [data-model.md](templates/data-model.md) | Architect |
| Network design | [network-design.md](templates/network-design.md) | Architect, Ops, Security |
| Updated traceability matrix | [requirements-traceability-matrix.md](../02-requirements/templates/requirements-traceability-matrix.md) | PM |
| Review checklist record | [review-checklist.md](checklists/review-checklist.md) | PMO/QA |

## 7. Roles and Responsibilities (RACI)

| Activity | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|
| Architecture and ADRs | I | I | I | A/R | C | I | C | C |
| Screen design | I | I | A | R | C | C | I | I |
| External interface design | I | I | C | A/R | C | C | C | C |
| Logical data model | I | I | C | A/R | C | I | I | C |
| Network design | I | I | I | A/R | I | I | C | C |
| Security design | I | I | I | R | C | I | C | A |
| Operations and migration approach | C | I | C | R | I | I | A | C |
| Design review and approval | A | R | R | R | C | C | C | C |

## 8. Reviews and Quality Gate

Review deliverables with the [basic design review checklist](checklists/review-checklist.md), following the [review process](../../docs/review-process.md). Screen designs require a user walkthrough; interface specifications require sign-off by each counterpart system owner. Record the gate in the [phase-gate review record](../../management/templates/phase-gate-review-record.md).

Exit criteria:

- [ ] Every approved requirement is mapped to at least one design element in the traceability matrix.
- [ ] Architecture satisfies each NFR, with evidence (calculation, spike result, or reference) for critical ones.
- [ ] Significant decisions are recorded as ADRs with status "Accepted".
- [ ] Screen specifications are approved by the business owner after a user walkthrough.
- [ ] Every external interface specification is signed off by the counterpart owner.
- [ ] Security, operations, and migration approaches are reviewed by Security and Ops.
- [ ] Open issues have owners and due dates; none blocks detailed design.

## 9. Metrics

| Metric | Definition | Typical target |
|---|---|---|
| Design coverage | Approved requirements with design reference / total approved requirements | 100% |
| Review defect density | Defects per 10 pages of design | Within organizational baseline range |
| Interface agreement rate | Interfaces signed off by counterpart / total interfaces | 100% at gate |
| ADR count and status | ADRs Accepted vs. Proposed | No Proposed ADR blocking detailed design |
| Requirement change rate during design | Change requests raised / baselined requirements | < 5% |

## 10. Common Pitfalls

- **Architecture without NFR evidence**: the design "should be fast enough" with no sizing or spike results.
- **Late interface agreement**: counterpart teams are engaged only in testing, causing format and timing mismatches.
- **Screens designed without users**: layouts look fine to designers but slow real operations.
- **Decisions not recorded**: the rationale behind choices is lost, and the same debates recur later.
- **Ignoring operations**: monitoring, job scheduling, backup, and log design are postponed to release.
- **Data model by screen**: tables mirror screens instead of business entities, causing duplication and inconsistency.
- **Scope creep via design**: designers add "nice to have" features not in the requirements baseline.

## 11. Tailoring

| Context | Tailoring |
|---|---|
| Agile / iterative | Define the architecture runway and key ADRs up front; design screens and interfaces per iteration just in time, keeping the documents living. |
| Package / SaaS | Focus on configuration design, add-on design, and interface design; the architecture is mostly given. |
| Small system | Merge basic and detailed design into one design document; keep ADRs for significant decisions. |
| Existing network, no changes | Keep only the communication flows and availability sections of the network design. |
| Many external systems | Create one interface specification per interface and hold a dedicated interface review board. |

See [tailoring guide](../../docs/tailoring.md) for general rules.

## 12. References

- PMBOK Guide 8th edition: Scope, Risk, and Resources performance domains
- IEEE 1016 (software design descriptions)
- C4 model (context, container, component, code)
- Architecture Decision Records (Michael Nygard)
- ISO/IEC 25010, OWASP ASVS
- IPA Common Frame (SLCP-JCF): system architecture design process
- [Lifecycle overview](../../docs/lifecycle.md), [Review process](../../docs/review-process.md)

---

[← Previous: 02 Requirements Analysis and Definition](../02-requirements/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next: 04 Detailed Design →](../04-detailed-design/README.md)
