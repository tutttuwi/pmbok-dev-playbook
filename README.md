# PMBOK Dev Playbook

[English](README.md) | [日本語](README.ja.md)

A text-only, bilingual playbook for running software development projects in line with the PMBOK® Guide. It collects, for every phase from concept to operations:

- **How to proceed** — a process guide with entry/exit criteria, activities, RACI, metrics, and pitfalls
- **Document templates** — ready-to-copy Markdown templates for each deliverable
- **Review checklists** — concrete review perspectives with IDs, priorities, and a review record

**Read it as a website: <https://tutttuwi.github.io/pmbok-dev-playbook/>** (English / 日本語)

Everything is written in Markdown, [Mermaid](https://mermaid.js.org/), and [Marp](https://marp.app/). Network diagrams are rendered to SVG with [Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher) from text sources. There are no Excel, Word, or PowerPoint files, so every document can be diffed, reviewed in pull requests, and versioned with the code.

## Lifecycle at a Glance

```mermaid
flowchart TB
    subgraph DEFINE["Define"]
        direction LR
        P01["01 Concept"] --> P02["02 Requirements"] --> P03["03 Basic Design"] --> P04["04 Detailed Design"]
    end
    subgraph BUILD["Build and Verify"]
        direction LR
        P05["05 Implementation"] --> P06["06 Unit Test"] --> P07["07 Integration Test"] --> P08["08 External Integration Test"]
        P08 --> P09["09 Performance Test"] --> P10["10 Security Test"] --> P11["11 System Integration Test"]
    end
    subgraph RUN["Transition and Run"]
        direction LR
        P12["12 Release"] --> P13["13 Operations"]
    end
    DEFINE --> BUILD --> RUN
    PM["Project Management (all phases)"] -.- DEFINE
    PM -.- BUILD
    PM -.- RUN
```

See [Lifecycle Overview](docs/lifecycle.md) for the V-model, phase gates, and the deliverables matrix.

## Phases

| # | Phase | Guide | Key templates | Review checklist |
|---|---|---|---|---|
| 01 | Concept and Initiation | [Guide](phases/01-concept/README.md) | [Concept proposal](phases/01-concept/templates/concept-proposal.md), [Business case](phases/01-concept/templates/business-case.md), [Project charter](phases/01-concept/templates/project-charter.md) | [Checklist](phases/01-concept/checklists/review-checklist.md) |
| 02 | Requirements Analysis and Definition | [Guide](phases/02-requirements/README.md) | [Requirements definition](phases/02-requirements/templates/requirements-definition.md), [Non-functional requirements](phases/02-requirements/templates/non-functional-requirements.md), [Use case](phases/02-requirements/templates/use-case-specification.md), [Traceability matrix](phases/02-requirements/templates/requirements-traceability-matrix.md) | [Checklist](phases/02-requirements/checklists/review-checklist.md) |
| 03 | Basic Design | [Guide](phases/03-basic-design/README.md) | [Basic design](phases/03-basic-design/templates/basic-design-document.md), [ADR](phases/03-basic-design/templates/architecture-decision-record.md), [Screen](phases/03-basic-design/templates/screen-specification.md), [Interface](phases/03-basic-design/templates/interface-specification.md), [Data model](phases/03-basic-design/templates/data-model.md), [Network](phases/03-basic-design/templates/network-design.md) | [Checklist](phases/03-basic-design/checklists/review-checklist.md) |
| 04 | Detailed Design | [Guide](phases/04-detailed-design/README.md) | [Detailed design](phases/04-detailed-design/templates/detailed-design-document.md), [API](phases/04-detailed-design/templates/api-specification.md), [Physical DB](phases/04-detailed-design/templates/physical-database-design.md), [Batch job](phases/04-detailed-design/templates/batch-job-design.md) | [Checklist](phases/04-detailed-design/checklists/review-checklist.md) |
| 05 | Implementation | [Guide](phases/05-implementation/README.md) | [Coding standards](phases/05-implementation/templates/coding-standards.md), [Development workflow](phases/05-implementation/templates/development-workflow.md), [Environment setup](phases/05-implementation/templates/environment-setup.md) | [Checklist](phases/05-implementation/checklists/review-checklist.md) |
| 06 | Unit Test | [Guide](phases/06-unit-test/README.md) | [Plan](phases/06-unit-test/templates/unit-test-plan.md), [Specification](phases/06-unit-test/templates/unit-test-specification.md), [Report](phases/06-unit-test/templates/unit-test-report.md) | [Checklist](phases/06-unit-test/checklists/review-checklist.md) |
| 07 | Integration Test (internal) | [Guide](phases/07-integration-test/README.md) | [Plan](phases/07-integration-test/templates/integration-test-plan.md), [Specification](phases/07-integration-test/templates/integration-test-specification.md), [Report](phases/07-integration-test/templates/integration-test-report.md) | [Checklist](phases/07-integration-test/checklists/review-checklist.md) |
| 08 | External Integration Test | [Guide](phases/08-external-integration-test/README.md) | [Plan](phases/08-external-integration-test/templates/external-integration-test-plan.md), [Interface test spec](phases/08-external-integration-test/templates/interface-test-specification.md), [Report](phases/08-external-integration-test/templates/external-integration-test-report.md) | [Checklist](phases/08-external-integration-test/checklists/review-checklist.md) |
| 09 | Performance Test | [Guide](phases/09-performance-test/README.md) | [Plan](phases/09-performance-test/templates/performance-test-plan.md), [Scenario](phases/09-performance-test/templates/performance-test-scenario.md), [Report](phases/09-performance-test/templates/performance-test-report.md) | [Checklist](phases/09-performance-test/checklists/review-checklist.md) |
| 10 | Security (Vulnerability) Test | [Guide](phases/10-security-test/README.md) | [Threat model](phases/10-security-test/templates/threat-model.md), [Plan](phases/10-security-test/templates/security-test-plan.md), [Assessment report](phases/10-security-test/templates/vulnerability-assessment-report.md) | [Checklist](phases/10-security-test/checklists/review-checklist.md) |
| 11 | System Integration Test | [Guide](phases/11-system-integration-test/README.md) | [Plan](phases/11-system-integration-test/templates/system-test-plan.md), [Scenario](phases/11-system-integration-test/templates/system-test-scenario.md), [Report](phases/11-system-integration-test/templates/system-test-report.md) | [Checklist](phases/11-system-integration-test/checklists/review-checklist.md) |
| 12 | Release | [Guide](phases/12-release/README.md) | [Release plan](phases/12-release/templates/release-plan.md), [Runbook](phases/12-release/templates/release-runbook.md), [Release notes](phases/12-release/templates/release-notes.md), [Ops handover](phases/12-release/templates/operations-handover.md) | [Checklist](phases/12-release/checklists/review-checklist.md), [Go-live](phases/12-release/checklists/go-live-checklist.md) |
| 13 | Operations | [Guide](phases/13-operations/README.md) | [Operations design](phases/13-operations/templates/operations-design.md), [Service levels](phases/13-operations/templates/service-level-definition.md), [Postmortem](phases/13-operations/templates/incident-postmortem.md), [Ops report](phases/13-operations/templates/operations-report.md) | [Checklist](phases/13-operations/checklists/review-checklist.md) |

## Cross-Phase Project Management

[Project management](management/README.md) templates that run across all phases: project management plan, WBS, schedule, stakeholder register, communication plan, RACI, risk register, issue log, change request, status report, meeting minutes, quality management plan, defect management guideline, phase gate review record, lessons learned, and project closure report. Gate and health checks are in [phase gate checklist](management/checklists/phase-gate-checklist.md) and [project health checklist](management/checklists/project-health-checklist.md).

## Agile and Hybrid Projects

The [agile edition](agile/README.md) maps the 13 phases to Scrum events and artifacts and adds templates for the [Definition of Ready](agile/templates/definition-of-ready.md), the [Definition of Done](agile/templates/definition-of-done.md) (story, sprint, and release levels), user stories, sprint planning, sprint review, retrospectives, and release burnup, plus a [sprint review checklist](agile/checklists/sprint-review-checklist.md).

## Filled-in Examples

The [AOMS example](examples/aoms/README.md) shows 20 documents filled in for one fictional project — a B2B order management system integrated with an ERP — from the project charter to the first production incident postmortem. See [examples](examples/README.md).

## Reference Documents

| Document | Description |
|---|---|
| [Lifecycle overview](docs/lifecycle.md) | Phase flow, V-model, phase gates, deliverables matrix |
| [PMBOK mapping](docs/pmbok-mapping.md) | How principles, performance domains, and focus areas map to the phases |
| [Review process](docs/review-process.md) | How to plan and run reviews, severity definitions, review metrics |
| [Tailoring guide](docs/tailoring.md) | Adapting the playbook to project size, agile/hybrid delivery, and contracts |
| [Glossary](docs/glossary.md) | English–Japanese terminology |

## Slides (Marp)

| Deck | Use |
|---|---|
| [Process overview](slides/process-overview.slides.md) | Explain this playbook to a team |
| [Project kickoff](slides/project-kickoff.slides.md) | Kickoff meeting template |
| [Phase gate review](slides/phase-gate-review.slides.md) | Gate review meeting template |

Render with the [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) extension or the CLI:

```bash
npx @marp-team/marp-cli slides/project-kickoff.slides.md --html -o kickoff.html
```

## How to Use

1. Read the [lifecycle overview](docs/lifecycle.md) and the [tailoring guide](docs/tailoring.md). Decide which phases, deliverables, and gates your project needs.
2. Copy the templates you need into your project repository (for example `docs/project/`). Keep the document IDs and revision history.
3. Before each phase gate, review the deliverables with the phase checklist and record the result with the [phase gate review record](management/templates/phase-gate-review-record.md).
4. Feed lessons learned back into this playbook through issues or pull requests.

## Basis and Disclaimer

- The structure follows the **PMBOK® Guide – Eighth Edition** (six principles, seven performance domains, five focus areas) and cross-references the **Sixth Edition** knowledge areas that many organizations still use. See [PMBOK mapping](docs/pmbok-mapping.md).
- Phase names follow the waterfall / V-model terminology common in Japanese system integration projects (see also IPA 共通フレーム). Agile and hybrid adaptations are covered in the [tailoring guide](docs/tailoring.md).
- This repository contains original explanatory content only and does not reproduce text from the PMBOK® Guide. PMI, PMBOK, and PMP are registered marks of the Project Management Institute, Inc. This project is not affiliated with or endorsed by PMI.

## Building the Website

The site is built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) and published to GitHub Pages on every push to `main`.

```bash
pip install -r requirements-docs.txt
python3 scripts/build_site.py --serve
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Every English document needs a Japanese counterpart (`*.ja.md`); `./scripts/check-translations.sh` verifies this in CI.

## License

[MIT](LICENSE)
