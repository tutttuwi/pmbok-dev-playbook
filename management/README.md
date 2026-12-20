# Project Management (Cross-Phase)

[English](README.md) | [日本語](README.ja.md)

The phase guides under `phases/` describe **what the team builds** in each step of the lifecycle. This directory describes **how the project is managed** across all 13 phases: planning baselines, tracking progress, controlling change, handling risks and issues, running phase gates, and closing the project.

## 1. Purpose

- Give the project manager (PM) and PMO one consistent set of management artifacts that live from Concept to Operations.
- Make the link between PMBOK Guide 8th edition concepts (performance domains and focus areas) and day-to-day project work explicit.
- Define when each management artifact is created, who updates it, and which phase gate consumes it.

## 2. Lifecycle and Phase Gates

Management work runs in parallel with the 13 engineering phases. Phase gates (G0 to G6) are the formal decision points where the sponsor or steering committee decides to proceed, proceed with conditions, rework, or stop.

```mermaid
flowchart LR
    P01["01 Concept"] --> G0{"G0 Concept approval"}
    G0 --> P02["02 Requirements"] --> G1{"G1 Requirements baseline"}
    G1 --> P03["03 Basic Design"] --> P04["04 Detailed Design"] --> G2{"G2 Design baseline"}
    G2 --> P05["05 Implementation"] --> P06["06 Unit Test"] --> G3{"G3 Build complete"}
    G3 --> P07["07 Integration Test"] --> P08["08 External Integration Test"]
    P08 --> P09["09 Performance Test"] --> P10["10 Security Test"] --> P11["11 System Integration Test"]
    P11 --> G4{"G4 Test complete"} --> P12["12 Release"] --> G5{"G5 Go-live"}
    G5 --> P13["13 Operations"] --> G6{"G6 Closure"}
```

| Gate | Name | Held at | Key question |
|---|---|---|---|
| G0 | Concept approval | End of [01 Concept](../phases/01-concept/README.md) | Is the business case strong enough to fund the project? |
| G1 | Requirements baseline | End of [02 Requirements](../phases/02-requirements/README.md) | Are the requirements complete and agreed so that scope can be baselined? |
| G2 | Design baseline | End of [04 Detailed Design](../phases/04-detailed-design/README.md) | Is the design approved and buildable within the plan? |
| G3 | Build complete | End of [06 Unit Test](../phases/06-unit-test/README.md) | Is the code complete and unit-tested to the agreed quality level? |
| G4 | Test complete | End of [11 System Integration Test](../phases/11-system-integration-test/README.md) | Has the system met functional and non-functional acceptance criteria? |
| G5 | Go-live | Within [12 Release](../phases/12-release/README.md), before cutover | Are the system, the organization, and operations ready for production? |
| G6 | Closure | After hypercare in [13 Operations](../phases/13-operations/README.md) | Have the benefits been handed over and the project formally closed? |

> Basic Design may also be approved at an intermediate review before Detailed Design starts. Large projects often treat it as a separate gate (G2a). See [Tailoring](../docs/tailoring.md).

## 3. PMBOK 8th Edition Alignment

### 3.1 Performance domains

| Performance domain | What we manage in this playbook | Main templates |
|---|---|---|
| Governance | Decision rights, steering committee, phase gates, change control board, tailoring decisions | [Project management plan](templates/project-management-plan.md), [Change request](templates/change-request.md), [Phase gate review record](templates/phase-gate-review-record.md) |
| Scope | Work breakdown, scope baseline, deliverable ownership, requirements traceability | [WBS](templates/wbs.md), [RACI matrix](templates/raci-matrix.md) |
| Schedule | Milestones, phase gates, critical path, schedule variance | [Schedule](templates/schedule.md), [Status report](templates/status-report.md) |
| Finance | Budget baseline, cost tracking, earned value, contingency and management reserve | [Project management plan](templates/project-management-plan.md), [Status report](templates/status-report.md) |
| Stakeholders | Identification, engagement, communication, expectations | [Stakeholder register](templates/stakeholder-register.md), [Communication plan](templates/communication-plan.md), [Meeting minutes](templates/meeting-minutes.md) |
| Resources | Team structure, roles, responsibilities, skills, vendors | [RACI matrix](templates/raci-matrix.md), [Project management plan](templates/project-management-plan.md) |
| Risk | Threats and opportunities, issues, quality risks, defects | [Risk register](templates/risk-register.md), [Issue log](templates/issue-log.md), [Quality management plan](templates/quality-management-plan.md), [Defect management guideline](templates/defect-management-guideline.md) |

Quality is not a separate domain in the 8th edition; it is embedded in every domain through the principle "Embed quality into processes and deliverables". In this playbook it is managed through the quality management plan, the defect management guideline, and the review checklists of each phase.

### 3.2 Focus areas

| Focus area | When it is most active | Typical management work |
|---|---|---|
| Initiating | Phase 01 | Business case, project charter, initial stakeholder register |
| Planning | Phases 01-02 (and re-planning at every gate) | Project management plan, WBS, schedule, risk register, quality plan |
| Executing | Phases 03-12 | Directing the team, meetings, managing vendors, engaging stakeholders |
| Monitoring and Controlling | Throughout | Status reports, risk/issue/change control, quality metrics, phase gates |
| Closing | Phases 12-13 (and each phase end) | Lessons learned, closure report, contract and resource release |

See [PMBOK mapping](../docs/pmbok-mapping.md) for the full mapping including PMBOK 6th edition knowledge areas.

## 4. Template Index

| Template | Performance domain | Created (phase) | Updated |
|---|---|---|---|
| [Project management plan](templates/project-management-plan.md) | Governance, Finance, Resources | 01 (draft), 02 (baseline) | At every gate and on approved change |
| [WBS](templates/wbs.md) | Scope | 01 (high level), 02 (baseline) | On approved scope change |
| [Schedule](templates/schedule.md) | Schedule | 01 (milestones), 02 (baseline) | Weekly forecast; re-baseline only via change request |
| [Stakeholder register](templates/stakeholder-register.md) | Stakeholders | 01 | Monthly and at every gate |
| [Communication plan](templates/communication-plan.md) | Stakeholders | 01 | When stakeholders or cadence change |
| [RACI matrix](templates/raci-matrix.md) | Resources, Scope | 01 | When roles or deliverables change |
| [Risk register](templates/risk-register.md) | Risk | 01 | Weekly review; full reassessment at every gate |
| [Issue log](templates/issue-log.md) | Risk | 01 | Continuously; reviewed weekly |
| [Change request](templates/change-request.md) | Governance, Scope | 02 onwards (after first baseline) | Per request |
| [Status report](templates/status-report.md) | Schedule, Finance | 01 | Weekly or bi-weekly |
| [Meeting minutes](templates/meeting-minutes.md) | Stakeholders | 01 | Per meeting |
| [Quality management plan](templates/quality-management-plan.md) | Governance, Risk | 01 (draft), 02 (baseline) | At every gate |
| [Defect management guideline](templates/defect-management-guideline.md) | Risk | 02 (before first review) | When severity rules or tools change |
| [Phase gate review record](templates/phase-gate-review-record.md) | Governance | At each gate G0-G6 | Per gate |
| [Lessons learned](templates/lessons-learned.md) | Governance | 01 (register opened) | At every phase end and at closure |
| [Project closure report](templates/project-closure-report.md) | Governance, Finance | 13 | Once, at G6 |

## 5. Monitoring and Controlling Cycle

The core control loop runs every reporting period (typically weekly). Status reporting surfaces variances; variances become risks, issues, or change requests; decisions feed back into the plan and baselines.

```mermaid
flowchart TD
    A["Collect actuals<br/>(progress, effort, cost, defects)"] --> B["Status report<br/>(RAG, variance, forecast)"]
    B --> C{"Variance or new event?"}
    C -->|"Uncertain future event"| R["Risk register<br/>(assess, plan response)"]
    C -->|"Problem already occurring"| I["Issue log<br/>(assign, resolve)"]
    C -->|"Baseline must change"| CR["Change request<br/>(impact analysis)"]
    C -->|"Within tolerance"| N["No action<br/>(keep monitoring)"]
    R --> D["Decision forum<br/>(PM, steering committee, CCB)"]
    I --> D
    CR --> D
    D --> U["Update plan, baselines,<br/>registers and RACI"]
    U --> M["Communicate decisions<br/>(minutes, status report)"]
    M --> A
    N --> A
```

Escalation thresholds (example, tailor per project):

| Item | PM decides | Steering committee decides |
|---|---|---|
| Schedule variance | Up to 5 working days on non-critical path | Any slip of a gate date or go-live |
| Cost variance | Up to 3% of budget within contingency | Use of management reserve or > 3% |
| Scope change | Clarifications with no cost/schedule impact | Any change to the scope baseline |
| Risk | Score < 12 | Score >= 12 or escalate strategy |

## 6. Checklists

| Checklist | Used when | ID range |
|---|---|---|
| [Phase gate checklist](checklists/phase-gate-checklist.md) | Preparing for and running each gate G0-G6 | PM-01 onwards |
| [Project health checklist](checklists/project-health-checklist.md) | Monthly PMO health check or independent assurance review | PM-101 onwards |

## 7. Management Cadence

| Event | Frequency | Main inputs | Main outputs |
|---|---|---|---|
| Team stand-up | Daily | Task board | Blockers to issue log |
| PM / team lead meeting | Weekly | Status, risk register, issue log | Status report, actions |
| Change control board (CCB) | Weekly or on demand | Change requests | Approved / rejected changes |
| Steering committee | Monthly and at gates | Status report, escalations | Decisions, gate records |
| PMO health check | Monthly | Project health checklist | Findings and recommendations |
| Lessons learned session | Each phase end | Retrospective notes | Lessons learned register |

## 8. Tailoring

- **Small projects (< 6 months, < 10 people):** merge the communication plan and RACI into the project management plan; combine G1 and G2; use a single risk/issue/change log.
- **Agile delivery:** keep gates G0, G4 (as release readiness), G5, and G6; replace the detailed WBS with a product backlog and release plan; use burn-up charts in the status report.
- **Regulated or contract-based projects:** keep all gates, make the change request mandatory for any baseline change, and keep signed gate records.

See [Tailoring](../docs/tailoring.md) and [Review process](../docs/review-process.md).

## 9. References

- PMBOK Guide 8th edition: principles, performance domains, focus areas (referenced by name only).
- [Lifecycle overview](../docs/lifecycle.md)
- [PMBOK mapping](../docs/pmbok-mapping.md)
- [Glossary](../docs/glossary.md)
- ITIL 4 (for handover to service management in phases 12-13).
