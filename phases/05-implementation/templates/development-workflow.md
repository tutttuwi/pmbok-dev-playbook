# Development Workflow: {{PROJECT}}

[English](development-workflow.md) | [日本語](development-workflow.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-IMP-002 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | |
| Reviewers | |
| Approver | |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Purpose

> 📝 **Guidance:** Describe how a change travels from a work item to production-ready code on the main branch. Keep it consistent with the repository settings (branch protection, CODEOWNERS, CI configuration) — the settings are what actually enforce the rules.

## 2. Branching Strategy

> 📝 **Guidance:** Choose one model and state why. Trunk-based development or GitHub Flow suits teams with continuous integration and frequent releases. Use release branches only when you must support several released versions at once.

| Item | Rule |
|---|---|
| Model | GitHub Flow (short-lived feature branches from `main`) |
| Protected branch | `main` — no direct pushes; merge via pull request only |
| Branch naming | `feature-<ticket>-<summary>`, `fix-<ticket>-<summary>`, `chore-<summary>` |
| Branch lifetime | ≤ 2 working days; rebase or merge `main` daily |
| Unfinished features | Hidden behind feature flags, not kept on long-lived branches |
| Release identification | Tag on `main` (`v1.4.0`, Semantic Versioning) |
| Hotfix | Branch from the release tag, merge back to `main` immediately |

```mermaid
gitGraph
    commit id: "v1.3.0" tag: "v1.3.0"
    branch feature-ORD-101
    checkout feature-ORD-101
    commit id: "Add order API"
    commit id: "Add unit tests"
    checkout main
    branch fix-ORD-115
    checkout fix-ORD-115
    commit id: "Fix rounding"
    checkout main
    merge fix-ORD-115 id: "PR 42"
    checkout feature-ORD-101
    merge main id: "Sync main"
    commit id: "Address review"
    checkout main
    merge feature-ORD-101 id: "PR 40"
    commit id: "v1.4.0" tag: "v1.4.0"
```

## 3. Commit Rules

- Use Conventional Commits: `<type>: <summary>` where type is `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, or `ci`.
- Reference the ticket in the body or footer (`Refs: ORD-101`).
- One logical change per commit; never commit generated files, secrets, or local configuration.

## 4. Pull Request Rules

| Item | Rule |
|---|---|
| Size | ≤ 400 changed lines (excluding generated files); split larger work |
| Description | What and why, linked ticket, test evidence, screenshots for UI, migration notes |
| Required approvals | 1 (2 for security-sensitive code, database migrations, and shared libraries) |
| Code owners | CODEOWNERS review required for owned paths |
| Required checks | All CI jobs in section 5 must pass |
| Review SLA | First response within 1 business day |
| Merge method | Squash merge; PR title becomes the commit message |
| Self-merge | Allowed only after approval and green CI |
| Review checklist | [Implementation review checklist](../checklists/review-checklist.md) |

Pull request template (example):

```markdown
## What and why

## Related ticket

## How it was tested

- [ ] Unit tests added or updated
- [ ] Manual check in dev environment

## Checklist

- [ ] No secrets or personal data in code, logs, or test data
- [ ] Design documents updated if behavior changed
- [ ] Database migration is backward compatible
```

## 5. CI Pipeline

```mermaid
flowchart LR
    A["Push / PR"] --> B["Build"]
    B --> C["Lint and<br/>format check"]
    C --> D["Unit tests<br/>+ coverage"]
    D --> E["SAST"]
    D --> F["Dependency scan<br/>(SCA)"]
    D --> G["Secret scan"]
    E --> H{"Quality gate"}
    F --> H
    G --> H
    H -->|"Pass"| I["Package artifact<br/>(immutable, versioned)"]
    H -->|"Fail"| X["Block merge<br/>and notify"]
    I --> J["Deploy to dev<br/>(main only)"]
    J --> K["Smoke test"]
```

| Stage | Tool (example) | Fails the build when |
|---|---|---|
| Build | {{BUILD_TOOL}} | Compilation or packaging error |
| Lint / format | {{LINTER}} | Any violation |
| Unit tests | {{TEST_RUNNER}} | Any test fails |
| Coverage | {{COVERAGE_TOOL}} | Line < 80% or branch < 70% on changed code |
| SAST | {{SAST_TOOL}} | New Critical or High finding |
| SCA | {{SCA_TOOL}} | Dependency with Critical or High CVE (CVSS ≥ 7.0) without accepted exception |
| Secret scan | {{SECRET_SCANNER}} | Any detected secret |
| Smoke test | {{SMOKE_TEST}} | Health check or key endpoint fails |

- Pipeline target duration: ≤ 10 minutes for pull requests.
- Flaky tests are quarantined within one day and fixed with a ticket; they are not simply retried.

## 6. Definition of Done

A work item is **Done** only when all of the following are true:

| No. | Criterion |
|---|---|
| 1 | Acceptance criteria of the story or task are met. |
| 2 | Code follows the [coding standards](coding-standards.md) and passes all CI checks. |
| 3 | Unit tests exist for new and changed behavior; coverage thresholds are met. |
| 4 | Pull request approved and merged to `main`. |
| 5 | Deployed to the dev environment and smoke tested. |
| 6 | Design documents, API specification, and runbooks are updated where behavior changed. |
| 7 | No known Critical or High defects remain open for the item. |
| 8 | Product Owner or Business Owner has accepted the item (for user-facing stories). |

## 7. Definition of Ready (optional)

- The story has acceptance criteria, a size estimate, and resolved dependencies.
- Required design elements (API, data, screen) are available.

## 8. Defect Handling During Implementation

- Defects found in code review are fixed in the same pull request; they are counted (category and severity) for metrics, not logged individually.
- Defects found after merge are logged according to the [defect management guideline](../../../management/templates/defect-management-guideline.md).

## 9. Roles

| Role | Responsibility |
|---|---|
| Author | Keeps PR small, self-reviews, provides test evidence |
| Reviewer | Reviews within SLA, focuses on correctness, design, security, and tests |
| Tech Lead | Owns this workflow, resolves disputes, approves exceptions |
| Release manager | Tags releases and maintains the changelog |
