# 13. Operations

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Run the service so that it keeps delivering the value promised in the business case: reliably, securely, and at a known cost. Operations is designed during the project (basic design onward) and becomes the steady state after handover. This guide covers both: designing operations before release and running them afterwards with continual improvement.

The guide combines two well-known bodies of practice:

- **ITIL 4** practices for the "what" of service management: incident, problem, change enablement, service request, monitoring and event management, release management.
- **SRE** concepts for setting and protecting reliability targets: SLI, SLO, and error budget.

## 2. PMBOK Alignment

| Item | Mapping |
|---|---|
| Focus area(s) | Closing (of the project), Monitoring and Controlling (of the service) |
| Performance domains (8th) | Governance, Finance, Risk, Stakeholders, Resources |
| Knowledge areas (6th) | Quality, Risk, Communications, Stakeholder, Cost |
| Principles most relevant | Focus on value; Integrate sustainability; Adopt a holistic view; Embed quality into processes and deliverables |

- **Focus on value**: benefits in the business case are measured during operations; operations reports are the evidence that the project delivered value.
- **Integrate sustainability**: run cost, energy-efficient capacity planning, and staff workload (on-call load, toil) are managed as first-class targets.
- **Risk**: residual risks from the project become operational risks with owners; postmortems feed new risks back to the register.
- **Governance**: change enablement and service level reviews give stakeholders a regular, formal view of the service.

## 3. Entry Criteria

- Operations design and service level definition are approved (drafted from basic design, finalized before release).
- Operations handover is accepted ([../12-release/templates/operations-handover.md](../12-release/templates/operations-handover.md)).
- Hypercare exit criteria are met.
- Support and maintenance contracts (internal or vendor) are in effect.

## 4. Inputs

| Input | Source |
|---|---|
| Non-functional requirements (availability, RPO/RTO, performance) | [../02-requirements/templates/non-functional-requirements.md](../02-requirements/templates/non-functional-requirements.md) |
| Basic design (architecture, operations-related design) | [../03-basic-design/templates/basic-design-document.md](../03-basic-design/templates/basic-design-document.md) |
| Network design (diagrams, devices, failure analysis) | [../03-basic-design/templates/network-design.md](../03-basic-design/templates/network-design.md) |
| Batch job design | [../04-detailed-design/templates/batch-job-design.md](../04-detailed-design/templates/batch-job-design.md) |
| Performance test report (capacity baseline) | [../09-performance-test/templates/performance-test-report.md](../09-performance-test/templates/performance-test-report.md) |
| Operations handover document, release notes | Phase 12 |
| Business case (benefits to be measured) | [../01-concept/templates/business-case.md](../01-concept/templates/business-case.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Operations design (from basic design)"] --> B["Service level definition (SLA / SLO)"]
    B --> C["Prepare monitoring, runbooks, on-call"]
    C --> D["Handover acceptance"]
    D --> E["Daily operations"]
    E --> F["Incident / request / change handling"]
    F --> G["Problem management and postmortems"]
    G --> H["Monthly operations report and service review"]
    H --> I["Improvement backlog"]
    I --> E
```

### 5.1 Design operations (before release)

Use the [operations design](templates/operations-design.md) template to define monitoring, alert levels, backup and restore, job operations, capacity management, access management, and the operational calendar. Define service levels and their measurement in the [service level definition](templates/service-level-definition.md).

### 5.2 ITIL 4 practices used in this playbook

| Practice | Goal | Key record | Typical trigger |
|---|---|---|---|
| Incident management | Restore normal service as quickly as possible | Incident ticket | Alert, user report |
| Problem management | Find and remove root causes; manage known errors | Problem record, postmortem | Sev 1/2 incident, recurring incidents |
| Change enablement | Maximize successful changes through risk-based approval | Change request | Release, configuration change, patch |
| Service request management | Fulfil standard user requests efficiently | Service request | Account creation, data extract |
| Monitoring and event management | Detect and classify meaningful state changes | Event, alert | Threshold, anomaly, log pattern |
| Release management | Make new and changed features available | Release plan, release notes | Planned release |

### 5.3 Incident flow

```mermaid
flowchart TD
    A["Detect (alert / user report)"] --> B["Log and classify"]
    B --> C{"Severity?"}
    C -- "Sev 1 / Sev 2" --> D["Declare major incident; assign incident commander"]
    C -- "Sev 3 / Sev 4" --> E["Assign to queue"]
    D --> F["Communicate status to stakeholders"]
    D --> G["Investigate and diagnose"]
    E --> G
    G --> H{"Workaround or fix?"}
    H -- "Needs change" --> I["Emergency change (change enablement)"]
    H -- "Workaround" --> J["Apply workaround"]
    I --> K["Restore and verify service"]
    J --> K
    K --> L["Close incident"]
    L --> M{"Sev 1/2 or recurring?"}
    M -- "Yes" --> N["Problem record and blameless postmortem"]
    M -- "No" --> O["Trend review in monthly report"]
    N --> P["Action items into improvement backlog"]
```

Severity guideline (align with the service level definition):

| Severity | Definition (example) | Response target | Update interval |
|---|---|---|---|
| Sev 1 | Service down or data loss for all users | 15 min | 30 min |
| Sev 2 | Major function unavailable or severe degradation; no workaround | 30 min | 1 h |
| Sev 3 | Partial function affected; workaround exists | 4 business hours | Daily |
| Sev 4 | Minor issue, cosmetic, or question | 2 business days | On change |

### 5.4 SRE: SLI, SLO, and error budget

- **SLI** (indicator): a measured ratio of good events, e.g. "successful requests with latency < 500 ms / all requests".
- **SLO** (objective): the target for the SLI over a window, e.g. 99.9% over 28 days.
- **Error budget**: 100% - SLO. At 99.9% over 28 days, about 40 minutes of "bad" time is allowed.
- **Error budget policy**: what happens when the budget is spent, e.g. feature releases pause and reliability work takes priority until the budget recovers. Agree this with the business owner in advance.
- SLA (contract with customers) should be looser than the SLO so that the team reacts before contractual penalties apply.

### 5.5 Postmortems and continual improvement

Write a [blameless postmortem](templates/incident-postmortem.md) for every Sev 1/2 incident and for any incident that consumed more than 25% of the monthly error budget. Review postmortems in the monthly service review using the [operations report](templates/operations-report.md).

```mermaid
flowchart LR
    A["Measure (SLI, KPIs, incidents)"] --> B["Review (monthly service review)"]
    B --> C["Decide improvements (backlog, priorities)"]
    C --> D["Implement (change enablement)"]
    D --> E["Verify effect"]
    E --> A
```

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| Operations design | [templates/operations-design.md](templates/operations-design.md) | Ops lead / Architect |
| Service level definition (SLA / SLO) | [templates/service-level-definition.md](templates/service-level-definition.md) | Service owner |
| Incident postmortem | [templates/incident-postmortem.md](templates/incident-postmortem.md) | Incident commander |
| Monthly operations report | [templates/operations-report.md](templates/operations-report.md) | Ops lead |
| Review checklist | [checklists/review-checklist.md](checklists/review-checklist.md) | PMO / QA |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| Operations design | I | A | C | C | R | C | I | R | C |
| Service level definition | C | A | C | R | C | I | I | R | I |
| Incident handling | I | I | I | C | C | C | I | A/R | C |
| Postmortem | I | I | C | I | R | R | I | A | C |
| Change enablement | I | I | C | C | C | R | C | A | C |
| Monthly operations report / service review | I | I | C | C | C | I | I | A/R | C |
| Security operations (patching, access review) | I | I | I | I | C | R | I | R | A |

> After project closure, "PM" responsibilities move to the service owner or application maintenance lead.

## 8. Reviews and Quality Gate (exit criteria)

| Review | Timing | Checklist |
|---|---|---|
| Operations design and service level review | Before system test (draft), before Go/No-Go (final) | [checklists/review-checklist.md](checklists/review-checklist.md) |
| Postmortem review | Within 5 business days of a Sev 1/2 incident | [checklists/review-checklist.md](checklists/review-checklist.md) (Postmortem section) |
| Monthly service review | Monthly | Operations report |

Operations has no "exit" in the project sense. The project closes when:

- the first one to three monthly service reviews show SLOs are met or have an agreed improvement plan;
- benefits measurement in the business case has started, with an owner;
- the project closure report is approved ([../../management/templates/project-closure-report.md](../../management/templates/project-closure-report.md)).

## 9. Metrics

| Metric | Definition | Typical target |
|---|---|---|
| SLO attainment | SLI vs. SLO per window | Met; error budget not exhausted |
| MTTA / MTTR | Mean time to acknowledge / restore | Within severity targets |
| Incident count by severity | Per month | Decreasing trend |
| Repeat incidents | Incidents with an already known cause | 0 for Sev 1/2 |
| Change success rate | Changes without incident or rollback / total | > 90% |
| Postmortem action completion | Actions closed by due date / total | > 80% |
| Toil ratio | Manual, repetitive operations work / total ops work | < 50% |
| Service request lead time | Request to fulfilment | Within catalog target |

## 10. Common Pitfalls

- Operations design starts after release, so monitoring is added only after the first outage.
- Every alert pages someone; on-call fatigue makes real alerts get ignored.
- SLA, SLO, and internal targets are mixed up, and nobody can say whether the service is "good".
- Postmortems blame individuals, so people stop reporting near misses.
- Action items from postmortems have no owner or due date and are never done.
- Backups are taken but restore has never been tested.
- Access rights granted during the project remain for years.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Small internal system, business hours only | One SLO (availability), simplified severity table, quarterly report |
| 24/7 customer-facing service | Multiple SLOs per user journey, follow-the-sun on-call, formal error budget policy |
| Outsourced operations | SLA and reporting obligations in the contract; joint monthly service review |
| DevOps team "you build it, you run it" | Developers join on-call; change enablement through automated pipeline controls |

See [../../docs/tailoring.md](../../docs/tailoring.md).

## 12. References

- ITIL 4: service value system and the practices listed in 5.2
- Site Reliability Engineering concepts: SLI / SLO / error budget, blameless postmortem, toil
- IPA 非機能要求グレード (operability and maintainability items)
- ISO/IEC 25010 (reliability, maintainability)
- [../../docs/lifecycle.md](../../docs/lifecycle.md), [../../docs/glossary.md](../../docs/glossary.md)

---

[← 12 Release](../12-release/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Project management →](../../management/README.md)
