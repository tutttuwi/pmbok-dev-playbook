# Review Process

[English](review-process.md) | [日本語](review-process.ja.md)

Reviews are the cheapest way to find defects: a requirement error found in a requirements review costs a fraction of the same error found in system testing. This document defines how reviews are planned, run, and measured. The phase-specific review perspectives are in each phase's `checklists/review-checklist.md`.

## 1. Review Types

| Type | Formality | Purpose | Typical use |
|---|---|---|---|
| Self-check | Low | Author verifies the deliverable against the checklist before requesting review | Every deliverable |
| Peer review / pull request review | Low–Medium | A colleague reviews asynchronously | Code, small design changes, test cases |
| Walkthrough | Medium | Author explains the deliverable to build shared understanding and collect feedback | Early drafts, requirements with users |
| Technical review | Medium–High | Experts evaluate technical soundness and alternatives | Architecture, ADRs, detailed design |
| Inspection | High | Trained roles, entry/exit criteria, defect logging, metrics | Requirements and basic design baselines, critical modules |
| Management review / phase gate | High | Decide whether to proceed based on evidence | End of each phase (G0–G6) |

Choose the type according to the risk of the deliverable. Baselines that many downstream activities depend on (requirements, interfaces, data model) deserve an inspection.

## 2. Review Flow

```mermaid
flowchart TD
    A["Plan review<br/>scope, type, reviewers, date"] --> B["Author self-check<br/>with phase checklist"]
    B --> C{"Entry criteria met?"}
    C -- "No" --> B
    C -- "Yes" --> D["Distribute materials<br/>at least 2 business days before"]
    D --> E["Individual preparation<br/>reviewers log findings"]
    E --> F["Review meeting<br/>confirm findings, classify severity"]
    F --> G["Author fixes findings"]
    G --> H["Moderator verifies fixes"]
    H --> I{"Exit criteria met?"}
    I -- "No" --> G
    I -- "Yes" --> J["Record result and metrics<br/>baseline the deliverable"]
```

### Entry criteria

- The author has completed the self-check with the phase checklist.
- The deliverable is complete enough to review (no "TBD" in the reviewed scope, or TBDs are listed explicitly).
- Referenced inputs are baselined or their status is stated.
- Reviewers and the moderator are assigned and have the materials in advance.

### Exit criteria

- All findings are classified and have an owner.
- All Critical and Major findings are fixed and verified; Minor findings are fixed or scheduled.
- Open questions are recorded in the [issue log](../management/templates/issue-log.md).
- The review record is stored with the deliverable.

## 3. Roles

| Role | Responsibility |
|---|---|
| Author | Prepares the deliverable, performs the self-check, fixes findings |
| Moderator / facilitator | Plans the review, enforces entry/exit criteria, keeps the meeting focused on finding (not solving) problems |
| Reviewer | Prepares individually and logs findings from an assigned perspective (e.g. business, architecture, security, testability, operations) |
| Recorder | Logs findings, decisions, and action items during the meeting |
| Approver | Accepts the deliverable as a baseline |

Assign reviewers by perspective. A requirements review, for example, needs the business owner (correctness), the architect (feasibility), a tester (testability), and operations (operability).

## 4. Finding Classification

### Severity

| Severity | Definition | Example |
|---|---|---|
| Critical | Makes the deliverable unusable or would cause a serious failure, security incident, or legal issue if not fixed | Missing authentication requirement; wrong calculation rule for billing |
| Major | Causes a functional defect, significant rework, or a gap against requirements | Interface field length mismatch between systems; missing error handling path |
| Minor | Does not affect function but reduces clarity, consistency, or maintainability | Ambiguous wording; inconsistent naming |
| Suggestion | Improvement idea; author decides | Alternative diagram layout |

### Finding type

| Type | Meaning |
|---|---|
| Missing | Required content is absent |
| Wrong | Content is incorrect |
| Ambiguous | Content can be interpreted in more than one way |
| Inconsistent | Content contradicts another part or another deliverable |
| Unverifiable | Content cannot be tested or measured |
| Non-compliant | Content violates a standard, guideline, or regulation |

### Finding log format

| No | Location | Type | Severity | Finding | Proposed action | Owner | Due | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | REQ-F-012 | Ambiguous | Major | "Fast response" is not measurable. | Define p95 response time target. | {{author}} | YYYY-MM-DD | Open |

## 5. Review Metrics

Measure reviews to improve them, not to judge individuals.

| Metric | Formula | Use |
|---|---|---|
| Review rate | Pages (or LOC) reviewed ÷ review hours | Too fast often means shallow review |
| Finding density | Findings ÷ pages (or KLOC) | Compare with historical baselines to judge review quality and document quality |
| Review effort ratio | Review hours ÷ creation hours | Typical target 10–20% for design documents |
| Severity distribution | Findings by severity | A high share of Critical/Major indicates upstream problems |
| Defect removal efficiency | Defects found in reviews ÷ (defects found in reviews + later phases) | Effectiveness of the review process overall |

Example targets (calibrate with your own data):

| Deliverable | Finding density target |
|---|---|
| Requirements definition | 0.5–1.5 findings per page |
| Basic design | 0.5–1.5 findings per page |
| Detailed design | 0.3–1.0 findings per page |
| Source code | 5–15 findings per KLOC |

Finding density far below the target suggests the review was too shallow; far above suggests the deliverable was not ready for review.

## 6. Good Practices

- Review against checklists, but also ask "what is missing?" — checklists cannot list everything.
- Keep review meetings under two hours; split large deliverables.
- Discuss findings, not people. The deliverable is reviewed, not the author.
- Do not redesign in the meeting. Record the finding and an owner.
- Trace findings to the checklist ID that would have caught them; update checklists when a recurring defect type escapes.
- Automate what can be automated (linters, static analysis, Markdown and Mermaid linting) so humans can focus on meaning.

---

[← PMBOK mapping](pmbok-mapping.md) | [README](../README.md) | [Tailoring →](tailoring.md)
