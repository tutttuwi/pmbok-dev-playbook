# Agile Edition: Scrum and Hybrid Projects

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

This edition explains how to run the playbook with Scrum, and how to combine Scrum with the predictive phases in a hybrid project. It does not replace the 13 phase guides. Instead, it shows where each phase's activities, deliverables, and review perspectives live inside sprints, and which decisions stay at the release or project level.

Use it together with the [lifecycle overview](../docs/lifecycle.md) (phase flow and gates) and the [tailoring guide](../docs/tailoring.md) (how to choose a life cycle and record the decision). This edition adds the sprint-level operating model, agile templates, and a sprint review checklist.

## 2. PMBOK Alignment

PMBOK treats the development approach as a tailoring decision: a project can be predictive, adaptive, or a hybrid of both, and the choice can differ per deliverable. Scrum is one adaptive approach; this playbook supports it without changing the performance domains or principles.

| Aspect | Mapping |
|---|---|
| Life cycle | Adaptive (Scrum) or hybrid (predictive definition and verification, adaptive build) |
| Focus areas | Initiating and Closing stay at project level; Planning, Executing, and Monitoring and Controlling repeat in every sprint |
| Performance domains (8th) | Scope, Schedule, Stakeholders, Resources, Risk (each sprint); Governance, Finance (each release and gate) |
| Principles most relevant | Focus on value; Embed quality into processes and deliverables; Build an empowered culture; Adopt a holistic view |

| Domain | How it shows up in Scrum |
|---|---|
| Governance | Phase gates become release-level decisions; the Product Owner decides within delegated authority; escalation rules are explicit |
| Scope | The product backlog is the evolving scope baseline; the release goal and Definition of Done bound what "done" means |
| Schedule | Fixed sprint length; release dates forecast from velocity ranges, not from task estimates |
| Finance | Cost per sprint is nearly fixed (team size × length); value delivered per sprint is tracked against the business case benefits |
| Stakeholders | The sprint review is the main stakeholder engagement event; feedback goes straight into the backlog |
| Resources | Stable, cross-functional team; capacity is planned per sprint |
| Risk | Risks become backlog items (spikes, mitigations); the risk register is reviewed at refinement and release planning |

## 3. When to Use

| Factor | Predictive | Hybrid | Adaptive (Scrum) |
|---|---|---|---|
| Requirements stability | Stable, fixed by contract or regulation | Business goals stable, detailed features evolve | Exploratory, frequent change expected |
| Contract | Fixed price with formal acceptance | Fixed price for definition, time-and-materials for build | Time-and-materials or internal team |
| External dependencies | Many, with fixed partner schedules | Several; partner tests need fixed windows | Few, or partners also work iteratively |
| Release frequency | One major release | A few planned releases | Continuous or every sprint |
| Customer availability | Limited; reviews at milestones | Available for sprint reviews | Product Owner available daily |
| Typical example | Regulatory system replacement | Japanese SI project with an ERP integration | New digital product or internal tool |
| How to use this playbook | Phases as written | 01–03 predictive, 04–07 in sprints, 08–12 predictive | All phases mapped to sprint activities (section 4) |

If two or more factors point to the predictive column, keep at least the requirements baseline (G1) and the release decision (G5) as formal gates.

## 4. Mapping Phases to Scrum

| Phase | Scrum events | Scrum artifacts and practices |
|---|---|---|
| [01 Concept](../phases/01-concept/README.md) | Before sprint 1; product vision workshop | [Product vision](templates/product-vision.md), business case, initial product backlog, release roadmap |
| [02 Requirements](../phases/02-requirements/README.md) | Refinement (continuous) | [User stories](templates/user-story.md) with acceptance criteria; NFRs as DoD items or backlog constraints; [Definition of Ready](templates/definition-of-ready.md) |
| [03 Basic Design](../phases/03-basic-design/README.md) | Sprint 0, refinement | Architecture runway, ADRs, initial threat model |
| [04 Detailed Design](../phases/04-detailed-design/README.md) | Sprint planning, refinement | Just-in-time design notes, API specification updated per story |
| [05 Implementation](../phases/05-implementation/README.md) | Sprint, daily scrum | Pull requests, CI, coding standards |
| [06 Unit Test](../phases/06-unit-test/README.md) | Sprint | TDD, coverage in CI; story-level [Definition of Done](templates/definition-of-done.md) |
| [07 Integration Test](../phases/07-integration-test/README.md) | Sprint, sprint review | Automated integration tests in CI; increment demo |
| [08 External Integration Test](../phases/08-external-integration-test/README.md) | Integration sprint or scheduled partner windows | Contract tests each sprint; joint test with partners before release |
| [09 Performance Test](../phases/09-performance-test/README.md) | Sprint (smoke), release hardening (load) | Performance budget in CI; release-level load test |
| [10 Security Test](../phases/10-security-test/README.md) | Sprint (SAST/SCA), before release (assessment) | Security items in DoD; penetration test before release |
| [11 System Integration Test](../phases/11-system-integration-test/README.md) | Release sprint | End-to-end scenarios, user acceptance on the release candidate |
| [12 Release](../phases/12-release/README.md) | Release decision after sprint review | [Release burnup](templates/release-burnup.md), runbook, go-live checklist |
| [13 Operations](../phases/13-operations/README.md) | Continuous; retrospective | SLOs, incidents and postmortem actions fed into the product backlog |

## 5. Cadence

```mermaid
flowchart TD
    PB["Product backlog"] --> REF["Refinement<br/>stories meet DoR"]
    REF --> SP["Sprint planning<br/>sprint goal and sprint backlog"]
    SP --> DEV["Development<br/>daily scrum, PRs, CI"]
    DEV --> INC["Increment<br/>meets sprint DoD"]
    INC --> SR["Sprint review<br/>demo and feedback"]
    SR --> RETRO["Sprint retrospective<br/>improvement actions"]
    SR -- "feedback" --> PB
    RETRO -- "next sprint" --> SP
    SR --> RD{"Release decision"}
    RD -- "Not yet" --> PB
    RD -- "Release" --> HARD["Release hardening<br/>08-11 release-level tests"]
    HARD --> GATE{"Gate G4 / G5<br/>release DoD met?"}
    GATE -- "No" --> PB
    GATE -- "Go" --> REL["12 Release"]
    REL --> OPS["13 Operations"]
    OPS -- "incidents, SLOs" --> PB
```

| Event | Timebox (2-week sprint) | Output |
|---|---|---|
| Refinement | Up to 10% of capacity | Stories that meet the DoR for the next 1–2 sprints |
| Sprint planning | Up to 4 hours | [Sprint plan](templates/sprint-plan.md): sprint goal, selected items, capacity |
| Daily scrum | 15 minutes | Adjusted plan for the next 24 hours; impediments raised |
| Sprint review | Up to 2 hours | [Sprint review record](templates/sprint-review-record.md); backlog updated |
| Sprint retrospective | Up to 1.5 hours | [Retrospective record](templates/sprint-retrospective.md) with owned actions |
| Release decision | 30 minutes after the review | Release / not yet; triggers gate G4/G5 when releasing to production |

Phase gates stay, but as release-level decisions: G0–G1 before sprint 1 (or at the first release plan), G2 at the end of sprint 0, G3 is replaced by the sprint DoD, and G4–G6 run per production release. See [Phase Gates](../docs/lifecycle.md#3-phase-gates).

## 6. Artifacts and Templates

| Template / checklist | Purpose | Used at |
|---|---|---|
| [Product vision](templates/product-vision.md) | Target users, problem, value, goals, release roadmap | Concept, G0 |
| [Definition of Ready](templates/definition-of-ready.md) | Criteria for a backlog item to enter a sprint | Refinement, sprint planning |
| [Definition of Done](templates/definition-of-done.md) | Three levels: story, sprint increment, release | Every story, sprint review, release decision |
| [User story](templates/user-story.md) | Story, Given/When/Then acceptance criteria, NFR tags, traceability | Refinement |
| [Sprint plan](templates/sprint-plan.md) | Sprint goal, capacity, selected items, risks | Sprint planning |
| [Sprint review record](templates/sprint-review-record.md) | Demo results, accepted / not accepted items, feedback | Sprint review |
| [Sprint retrospective](templates/sprint-retrospective.md) | Format, findings, actions with owners, follow-up | Retrospective |
| [Release burnup](templates/release-burnup.md) | Burnup chart, velocity, forecast range, release readiness | Each sprint review, release decision |
| [Sprint review checklist](checklists/sprint-review-checklist.md) | Review perspectives `AGL-01`… for each sprint | Refinement through release |

Project-level management templates still apply: [risk register](../management/templates/risk-register.md), [change request](../management/templates/change-request.md) (for changes to the release goal, budget, or contract scope — not for backlog reordering), and [status report](../management/templates/status-report.md).

## 7. Roles

| Role | Accountability | In hybrid projects |
|---|---|---|
| Product Owner | Maximizes product value; owns and orders the product backlog; accepts stories | Often the business owner or a delegate; aligned with the requirements baseline |
| Scrum Master | Effectiveness of the Scrum team; removes impediments; coaches | Coordinates with the PM on gates and reporting |
| Developers | Create a usable increment every sprint; own the sprint backlog and quality | Include testers; work with the SI partner's developers in one team where possible |
| Sponsor | Funds the project; decides at gates | Same as predictive |
| Project Manager | Integrates predictive and adaptive parts: contracts, budget, external dependencies, gates, risks | Owns the integrated schedule and status reporting |
| QA Lead | Test strategy across levels; release-level testing | Owns 08–11 test plans and release DoD evidence |
| Ops Lead | Operational readiness, SLOs, runbooks | Joins reviews of operability stories; owns operations handover |
| Security Lead | Security requirements, threat model, assessments | Defines security DoD items; owns the pre-release assessment |

| Activity | Sponsor | PM | Product Owner | Scrum Master | Developers | QA Lead | Ops Lead | Security Lead |
|---|---|---|---|---|---|---|---|---|
| Product vision and release roadmap | A | C | R | I | C | I | I | I |
| Order the product backlog | I | C | A/R | C | C | C | C | C |
| Refinement and DoR | | I | A | R | R | C | C | C |
| Sprint planning and sprint backlog | | I | C | R | A/R | C | | |
| Build the increment (DoD) | | I | C | C | A/R | C | C | C |
| Sprint review | I | C | A | R | R | C | C | C |
| Retrospective | | I | R | A | R | R | | |
| Release-level testing (08–11) | I | A | C | I | R | R | C | R |
| Release decision (G5) | A | R | R | I | C | R | R | R |

## 8. Quality: DoR and DoD

The [Definition of Ready](templates/definition-of-ready.md) keeps unclear work out of the sprint. The [Definition of Done](templates/definition-of-done.md) keeps quality built in rather than tested in at the end. The DoD has three levels:

| Level | Applies to | Examples of criteria | Evidence |
|---|---|---|---|
| Story | Each backlog item | Acceptance criteria pass; code reviewed; unit and integration tests in CI; no new Critical/High SAST/SCA findings; docs updated | Pull request, CI run |
| Sprint (increment) | The integrated increment at sprint review | All done stories deployed to the test environment; regression suite green; performance smoke within budget; no open Severity 1/2 defects | CI pipeline, sprint review record |
| Release | The release candidate | Release-level tests of phases [08](../phases/08-external-integration-test/README.md)–[11](../phases/11-system-integration-test/README.md) complete; [performance test](../phases/09-performance-test/README.md) and [security test](../phases/10-security-test/README.md) results accepted; [go-live checklist](../phases/12-release/checklists/go-live-checklist.md) passed | Test reports, gate record |

How non-functional requirements enter the DoD:

- **Performance**: response-time budgets for key endpoints are checked in CI (smoke) for every increment; the full load test is a release-level DoD item.
- **Security**: SAST, SCA, and secret scanning are story-level DoD items; threat model updates are required for stories tagged `security`; a vulnerability assessment is a release-level DoD item.
- **Operations readiness**: logging, metrics, alerts, and runbook updates are story-level DoD items for stories tagged `ops`; operations handover is a release-level DoD item.
- **Accessibility and other NFRs**: tag the story (see [user story](templates/user-story.md)) and add the corresponding acceptance criteria.

When an NFR cannot be met within one story, create an explicit backlog item for it rather than weakening the DoD.

## 9. Metrics

| Metric | Definition | Use |
|---|---|---|
| Velocity | Story points done per sprint (DoD met) | Forecast ranges only; never compare teams |
| Sprint goal success rate | Sprints whose goal was met / total sprints | Planning quality; target ≥ 80% |
| Release burnup | Cumulative points done vs total scope over sprints | Scope change and release forecast ([release burnup](templates/release-burnup.md)) |
| Escaped defects | Defects found after the sprint (in release testing or production) per sprint | DoD effectiveness; target downward trend |
| Lead time for changes | Commit → running in production (median) | DORA key; flow efficiency |
| Deployment frequency | Production deployments per period | DORA key |
| Change failure rate | Deployments causing an incident or rollback / total deployments | DORA key; target ≤ 15% |
| Time to restore service | Incident start → service restored (median) | DORA key; links to [Operations](../phases/13-operations/README.md) |

Report these in the [status report](../management/templates/status-report.md) for hybrid projects instead of percent-complete on predictive tasks.

## 10. Common Pitfalls

- **Water-Scrum-fall without saying so.** Sprints inside a predictive plan are fine, but make the gates and the fixed parts explicit; otherwise stakeholders expect agility the contract does not allow.
- **"Done" that is not done.** Stories accepted without tests, reviews, or deployment push work into a hardening phase that grows every sprint. Keep the DoD strict and visible.
- **NFRs deferred to the end.** Performance and security found at release time are the most expensive defects. Put budgets and scans into the sprint DoD.
- **Velocity as a target.** Pressure on velocity inflates estimates. Use it only for forecasting ranges.
- **Product Owner by committee.** Without one person who can order the backlog, sprint reviews turn into requirement negotiations.
- **Retrospective actions without owners.** Track actions in the next sprint backlog and review them at the next retrospective.
- **External partners forgotten.** Partners rarely work in sprints. Agree integration windows early and keep the external integration test plan.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Fixed-price contract | Keep G1 with a baseline of epics and acceptance criteria; manage change by swapping backlog items of equal size within the budget; record the rule in the contract |
| Multiple teams | Shared DoD and a single product backlog; add a cross-team refinement and integration review; consider a scaling framework only when coordination pain is real |
| Regulated domain | Keep traceability from requirement IDs to stories and tests (the [user story](templates/user-story.md) template carries it); retain CI evidence per release |
| Small internal tool | Skip the release burnup chart; use the story and sprint DoD levels only; keep security scans |
| Maintenance / operations team | Use Kanban with WIP limits; keep the DoD and retrospectives; measure lead time and change failure rate |

Record the decisions as described in the [tailoring guide](../docs/tailoring.md).

## 12. References

- Ken Schwaber and Jeff Sutherland, *The Scrum Guide* (2020)
- PMI, *Agile Practice Guide* (with Agile Alliance)
- PMI, *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)*, 8th edition — development approach and tailoring
- DORA (DevOps Research and Assessment), *Accelerate State of DevOps* reports — four key metrics
- Mike Cohn, *User Stories Applied* — user stories and acceptance criteria
- [Glossary](../docs/glossary.md), [Review process](../docs/review-process.md)

---

[← Lifecycle overview](../docs/lifecycle.md) | [README](../README.md) | [Tailoring guide →](../docs/tailoring.md)
