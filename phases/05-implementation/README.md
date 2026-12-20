# Phase 05: Implementation

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Implementation turns the approved detailed design into working, reviewed, and version-controlled code. The goal is not only "code that runs" but code that meets the coding standards, passes automated checks, is covered by unit tests, and can be maintained and operated by people other than its author.

Implementation and [Unit Test](../06-unit-test/README.md) are tightly coupled. Most teams write unit tests together with the code (test-first or test-alongside), so the two phases usually overlap in time. This phase focuses on how code is written, reviewed, and merged; the next phase focuses on how unit testing is planned, measured, and reported.

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Executing, Monitoring and Controlling |
| Performance domains (8th) | Resources, Schedule, Scope, Risk |
| Knowledge areas (6th) | Quality, Resource, Schedule, Integration |
| Principles most relevant | Embed quality into processes and deliverables; Build an empowered culture |

- **Quality**: quality is built in through standards, automation (linters, static analysis, CI), and code review rather than inspected in at the end.
- **Resources**: the team's skills, tooling, and development environments are managed resources. Onboarding time and environment availability directly affect throughput.
- **Schedule**: progress is measured by merged and tested work items, not by "percent coded". Use burn-up charts or earned value on completed work packages.
- **Empowered culture**: developers own their code quality; reviews are a learning mechanism, and the Definition of Done is agreed by the team.

## 3. Entry Criteria

- Detailed design for the target scope is approved (or, in agile, the story meets the Definition of Ready).
- Coding standards, development workflow, and CI pipeline are defined.
- Development environments and repositories are available, and access is granted.
- Unit test policy (coverage targets, tools) is agreed with the [Unit Test](../06-unit-test/README.md) owner.

## 4. Inputs

| Input | Source |
|---|---|
| Detailed design document, API specification, physical database design, batch job design | [Phase 04](../04-detailed-design/README.md) |
| Non-functional requirements (performance, security) | [Phase 02](../02-requirements/README.md) |
| Architecture decision records | [Phase 03](../03-basic-design/README.md) |
| Quality management plan | [Quality management plan](../../management/templates/quality-management-plan.md) |
| Schedule and WBS | [Schedule](../../management/templates/schedule.md), [WBS](../../management/templates/wbs.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Set up standards,<br/>workflow, environments"] --> B["Pick work item<br/>(story / task)"]
    B --> C["Create short-lived<br/>branch"]
    C --> D["Write code and<br/>unit tests"]
    D --> E["Run local checks<br/>(lint, tests)"]
    E --> F["Open pull request"]
    F --> G["CI pipeline<br/>(build, test, scan)"]
    G -->|"Fail"| D
    G -->|"Pass"| H["Code review"]
    H -->|"Changes requested"| D
    H -->|"Approved"| I["Merge to main"]
    I --> J["Deploy to dev / test<br/>environment"]
    J --> K{"Scope complete?"}
    K -->|"No"| B
    K -->|"Yes"| L["Phase gate review"]
```

1. **Prepare the foundation.** Agree on [coding standards](templates/coding-standards.md), the [development workflow](templates/development-workflow.md), and the [environment setup](templates/environment-setup.md). Automate them (formatters, linters, pre-commit hooks, CI) before the first feature is written.
2. **Implement in small increments.** Keep pull requests small (guideline: under 400 changed lines) so reviews are fast and thorough.
3. **Write unit tests with the code.** A change without tests for new behavior is not done.
4. **Run automated checks.** CI runs build, unit tests, coverage, static analysis (SAST), dependency scanning (SCA), and secret scanning on every pull request.
5. **Review code.** At least one qualified reviewer approves each pull request using the [review checklist](checklists/review-checklist.md). Security-sensitive changes require a security-aware reviewer.
6. **Merge and deploy continuously.** Merged code is deployed automatically to a shared development or test environment.
7. **Track progress and defects.** Update the work item status, record defects found in review, and feed design gaps back through [change control](../../management/templates/change-request.md).

## 6. Deliverables

| Deliverable | Template | Owner | Notes |
|---|---|---|---|
| Coding standards | [coding-standards.md](templates/coding-standards.md) | Tech Lead | Enforced by tooling where possible |
| Development workflow | [development-workflow.md](templates/development-workflow.md) | Tech Lead | Branching, PR rules, CI, Definition of Done |
| Environment setup guide | [environment-setup.md](templates/environment-setup.md) | Tech Lead / Ops | New member can build in under one day |
| Source code and unit tests | Repository | Developers | Merged to main through reviewed pull requests |
| CI results and reports | CI system | Developers | Coverage, static analysis, dependency scan |
| Code review records | Pull requests + [review checklist](checklists/review-checklist.md) | Reviewers | PR history is the review record |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| Define standards and workflow | | I | C | | A | R | C | C | C |
| Set up environments and CI | | I | | | A | R | C | R | C |
| Write code and unit tests | | I | | | A | R | C | | |
| Code review | | | I | | A | R | | | C |
| Security-sensitive review | | | | | A | R | | | R |
| Progress and defect tracking | I | A | R | I | R | R | I | | |
| Phase gate approval | C | A | R | I | R | I | C | I | C |

## 8. Reviews and Quality Gate

Every merge to main passes through a pull request review. The phase gate (or the release readiness of each increment) checks the aggregate state:

- [ ] All in-scope work items are merged to main and deployed to the integration test environment.
- [ ] CI is green on main: build, unit tests, coverage threshold, lint, SAST, SCA, secret scan.
- [ ] No open findings of severity Critical or High from static analysis or dependency scanning (or each one is accepted with a documented reason and expiry date).
- [ ] Every pull request has at least one approval and resolved review comments.
- [ ] Unit test exit criteria of [Phase 06](../06-unit-test/README.md) are met for the scope.
- [ ] Deviations from the detailed design are reflected back into the design documents.
- [ ] The gate decision is recorded in the [phase gate review record](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Formula | Example target |
|---|---|---|
| Pull request size | Changed lines per PR (median) | ≤ 400 |
| Review lead time | PR opened → approved (median) | ≤ 1 business day |
| Review defect density | Review comments classified as defects / KLOC changed | Track trend; compare with baseline |
| Build success rate on main | Green builds / total builds | ≥ 95% |
| Static analysis findings | Open Critical/High findings | 0 |
| Code coverage | Line / branch coverage of changed code | ≥ 80% / ≥ 70% |
| Throughput | Work items completed per sprint or week | Stable or improving |

> Do not use lines of code as a productivity measure. Use it only to normalize defect counts.

## 10. Common Pitfalls

- **Big-bang merges.** Long-lived branches create painful merges and hide integration problems. Merge at least daily.
- **Review as formality.** Approving large PRs in minutes catches nothing. Limit PR size and expect reviewers to run or read the tests.
- **Standards without automation.** Style debates in reviews waste time. Let formatters and linters decide.
- **"Works on my machine."** Undocumented local setup causes inconsistent behavior. Containerize or script environments.
- **Secrets in the repository.** Use a secret manager and pre-commit secret scanning from day one.
- **Silent design changes.** Code that diverges from the design without updating it breaks traceability and test design.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Small team / start-up | Use GitHub Flow, one approval per PR, and lightweight standards maintained in the repository. |
| Large or multi-vendor team | Add formal code inspections for critical modules, CODEOWNERS, and a shared standards document per vendor. |
| Regulated domain | Require two approvals, signed commits, and retention of CI evidence. |
| Low-code / package customization | Replace coding standards with configuration standards; keep review and change tracking. |
| Maintenance project | Focus on regression risk: require tests for every bug fix that reproduce the bug first. |

See [tailoring guidance](../../docs/tailoring.md).

## 12. References

- OWASP Top 10 and OWASP ASVS — secure coding requirements
- NIST SSDF (SP 800-218) — secure software development practices
- ISO/IEC 25010 — maintainability characteristics
- IPA Common Frame (SLCP-JCF) — software construction process
- Trunk-based development and GitHub Flow — branching models
- [Defect management guideline](../../management/templates/defect-management-guideline.md), [Glossary](../../docs/glossary.md)

---

[← Previous phase: Detailed Design](../04-detailed-design/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase: Unit Test →](../06-unit-test/README.md)
