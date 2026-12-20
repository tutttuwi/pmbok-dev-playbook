# 12. Release

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Move the verified system into production safely, with a tested way back, and hand it over to the operations organization in a state it can run. Release is also where project closing begins: acceptance, handover, and lessons learned start here, not after the go-live party.

This phase answers four questions:

- **How** do we release? (strategy: big bang, phased, blue-green, canary, feature flags)
- **When and by whom** is each step executed? (release plan and runbook)
- **When do we stop and roll back?** (rollback criteria and decision points)
- **Who owns the system afterwards?** (hypercare and operations handover)

## 2. PMBOK Alignment

| Item | Mapping |
|---|---|
| Focus area(s) | Executing, Monitoring and Controlling, Closing |
| Performance domains (8th) | Governance, Stakeholders, Risk, Schedule, Resources |
| Knowledge areas (6th) | Integration, Communications, Risk, Stakeholder, Quality |
| Principles most relevant | Be an accountable leader; Focus on value; Embed quality into processes and deliverables; Build an empowered culture |

- **Governance**: the Go/No-Go meeting is a formal decision gate with named decision makers and recorded criteria. Nobody "just deploys".
- **Risk**: every cutover step has a rollback step, and rollback decision points are fixed in time before the release starts.
- **Stakeholders**: users, help desk, and partner systems are informed before, during, and after the release through a planned communication cadence.
- **Closing**: formal acceptance, transfer of ownership to operations, and lessons learned are started in this phase and finished with the project closure report.

## 3. Entry Criteria

- System Integration Test (including UAT) is complete and the test report is approved ([../11-system-integration-test/README.md](../11-system-integration-test/README.md)).
- Performance and security test results have no open Critical/High findings, or residual risks are formally accepted.
- The release candidate build is identified by an immutable version and artifact hash.
- The production environment is built and passed its infrastructure acceptance check.
- A change request for the production release is registered in the change management process ([../../management/templates/change-request.md](../../management/templates/change-request.md)).

## 4. Inputs

| Input | Source |
|---|---|
| System test report and UAT sign-off | Phase 11 |
| Performance test report / vulnerability assessment report | Phases 09, 10 |
| Release candidate artifacts and configuration | CI/CD pipeline |
| Data migration design and rehearsal results | Phases 04, 11 |
| Operations design (draft) | [../13-operations/templates/operations-design.md](../13-operations/templates/operations-design.md) |
| Risk register, issue log | [../../management/templates/risk-register.md](../../management/templates/risk-register.md), [../../management/templates/issue-log.md](../../management/templates/issue-log.md) |
| Communication plan | [../../management/templates/communication-plan.md](../../management/templates/communication-plan.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Select release strategy"] --> B["Write release plan"]
    B --> C["Write runbook and rollback steps"]
    C --> D["Rehearsal (cutover + rollback)"]
    D --> E{"Rehearsal OK?"}
    E -- "No" --> C
    E -- "Yes" --> F["Go/No-Go meeting"]
    F -- "No-Go" --> G["Fix, re-plan, re-schedule"]
    G --> D
    F -- "Go" --> H["Execute cutover per runbook"]
    H --> I{"Rollback criteria hit?"}
    I -- "Yes" --> J["Roll back and report"]
    I -- "No" --> K["Smoke test and business verification"]
    K --> L["Release announcement"]
    L --> M["Hypercare"]
    M --> N["Operations handover and acceptance"]
    N --> O["Lessons learned / project closure"]
```

### 5.1 Choose the release strategy

| Strategy | When it fits | Main risk | Rollback approach |
|---|---|---|---|
| Big bang | Replacement of a legacy system that cannot run in parallel; strong data coupling | Large blast radius | Restore backup and re-enable legacy system |
| Phased (by site, region, or function) | Many user groups; organizational change is the bottleneck | Long coexistence of old and new; interim interfaces | Stop the next wave; revert the current wave only |
| Blue-green | Stateless services; infrastructure supports two identical environments | Database schema must be compatible with both colors | Switch traffic back to the old color |
| Canary | High-traffic services with good observability | Needs reliable per-cohort metrics | Route 0% to the canary |
| Feature flags (dark launch) | Code is deployed continuously; business release is decoupled | Flag debt; untested flag combinations | Turn the flag off |

> Strategies can be combined. A common pattern is blue-green deployment with features hidden behind flags, then opened by user group.

### 5.2 Plan and rehearse

- Fix the cutover window, freeze period, and communication schedule in the [release plan](templates/release-plan.md).
- Write the [runbook](templates/release-runbook.md) step by step: operator, command or action, expected result, verification, and the matching rollback step.
- Rehearse the full cutover **and** the rollback in a production-like environment with production-scale data. Record the actual duration of every step; use it to set the timeline.
- Data migration: confirm record counts, checksums, and reconciliation reports in the rehearsal. Decide the point after which rollback means "reverse migration" rather than "restore".

### 5.3 Go/No-Go decision

Hold the Go/No-Go meeting 1-3 business days before cutover, and a short final check just before the start. Use the [go-live checklist](checklists/go-live-checklist.md). The decision, attendees, and conditions are recorded in the release plan.

### 5.4 Execute, verify, announce

- Follow the runbook exactly; deviations are approved by the release manager and logged.
- At each decision point, compare actual status with the rollback criteria. Do not extend the window silently.
- Run smoke tests and business verification by key users before opening to all users.
- Publish [release notes](templates/release-notes.md) to users and support.

### 5.5 Hypercare and handover

- Hypercare: a defined period (typically 2-6 weeks) when the project team supports operations with extended hours, a daily triage meeting, and a fast fix path.
- Handover: transfer documents, accounts, monitoring, and knowledge through the [operations handover](templates/operations-handover.md). Operations signs off when exit criteria are met.
- Start project closing: collect lessons learned ([../../management/templates/lessons-learned.md](../../management/templates/lessons-learned.md)) and prepare the [project closure report](../../management/templates/project-closure-report.md).

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| Release plan (incl. Go/No-Go record) | [templates/release-plan.md](templates/release-plan.md) | PM / Release manager |
| Release runbook (cutover and rollback) | [templates/release-runbook.md](templates/release-runbook.md) | Tech Lead |
| Release notes | [templates/release-notes.md](templates/release-notes.md) | PM |
| Operations handover document | [templates/operations-handover.md](templates/operations-handover.md) | PM / Ops lead |
| Go-live checklist (completed) | [checklists/go-live-checklist.md](checklists/go-live-checklist.md) | PMO / QA |
| Lessons learned | [../../management/templates/lessons-learned.md](../../management/templates/lessons-learned.md) | PM |
| Project closure report | [../../management/templates/project-closure-report.md](../../management/templates/project-closure-report.md) | PM |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| Select release strategy | I | A | C | C | R | C | I | C | I |
| Release plan | I | A/R | C | C | C | I | I | C | I |
| Runbook and rehearsal | I | A | I | I | R | R | C | R | C |
| Go/No-Go decision | A | R | C | C | C | I | C | C | C |
| Cutover execution | I | A | I | I | R | R | I | R | I |
| Business verification after cutover | I | C | I | A/R | C | I | R | I | I |
| Hypercare | I | A | I | C | R | R | I | R | C |
| Operations handover and acceptance | C | R | C | C | C | I | I | A | C |
| Lessons learned / closure | A | R | C | C | C | C | C | C | C |

## 8. Reviews and Quality Gate (exit criteria)

| Review | Timing | Checklist |
|---|---|---|
| Release plan and runbook review | Before rehearsal | [checklists/review-checklist.md](checklists/review-checklist.md) |
| Go/No-Go meeting | 1-3 days before cutover | [checklists/go-live-checklist.md](checklists/go-live-checklist.md) |
| Hypercare exit / handover acceptance | End of hypercare | [checklists/review-checklist.md](checklists/review-checklist.md) (Handover section) |

Exit criteria:

- The release is in production and business verification passed, **or** the rollback was completed and reported.
- No open Severity 1/2 incidents caused by the release at the end of hypercare.
- Operations has signed the handover acceptance.
- Lessons learned session held; closure report drafted. The phase gate is recorded in [../../management/templates/phase-gate-review-record.md](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Definition | Typical target |
|---|---|---|
| Rehearsal fidelity | Actual cutover duration / rehearsed duration | 0.9-1.2 |
| Runbook deviation count | Steps executed differently from the runbook | 0 unplanned |
| Change failure rate | Releases causing an incident or rollback / total releases | < 15% |
| Time to restore (if rollback) | Rollback decision to service restored | Within the planned rollback window |
| Hypercare incidents | Incidents by severity per week during hypercare | Decreasing trend, 0 Sev 1 by exit |
| Handover completeness | Handover items accepted / total items | 100% |

## 10. Common Pitfalls

- Rollback steps exist only as one line ("restore backup") and were never rehearsed.
- The cutover window is extended step by step during the night, and nobody decides to roll back in time.
- Data migration is rehearsed with a small data set, and the real run takes three times longer.
- Feature flags are left in place for months, creating untested combinations.
- Help desk learns about the release from users.
- Hypercare has no end criteria, so the project team never leaves and operations never takes ownership.
- Lessons learned are postponed "until things calm down" and never happen.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Continuous delivery with automated pipelines | Runbook becomes the pipeline definition plus a short manual checklist; Go/No-Go happens per business release, not per deploy |
| Small internal tool | Combine release plan and runbook; hypercare of a few days |
| Regulated or mission-critical system | Two rehearsals minimum, independent witness for cutover, signed Go/No-Go minutes |
| Vendor-delivered system | Add acceptance inspection (検収) against the contract before handover |

See [../../docs/tailoring.md](../../docs/tailoring.md).

## 12. References

- ITIL 4: Release management, Deployment management, Change enablement practices
- SRE: progressive rollout, canary analysis
- IPA SLCP-JCF (共通フレーム): installation and acceptance support processes
- [../../docs/lifecycle.md](../../docs/lifecycle.md), [../../docs/review-process.md](../../docs/review-process.md)

---

[← 11 System Integration Test](../11-system-integration-test/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [13 Operations →](../13-operations/README.md)
