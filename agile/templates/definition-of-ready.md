# Definition of Ready: {{PRODUCT_NAME}}

[English](definition-of-ready.md) | [日本語](definition-of-ready.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DOR-001 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | {{SCRUM_MASTER}} |
| Reviewers | Product Owner, Developers |
| Approver | {{PRODUCT_OWNER}} |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Purpose and Use

> 📝 **Guidance:** The Definition of Ready (DoR) is a team agreement, not a contract gate. It helps the Product Owner and Developers decide whether a product backlog item is clear enough to be selected at sprint planning. Keep it short (8–12 criteria). The Scrum Guide does not require a DoR; use it when unclear stories repeatedly disrupt sprints.

| Item | Value |
|---|---|
| Applies to | All product backlog items selected for a sprint (stories, enablers, spikes) |
| Checked at | Refinement (by Developers and the Product Owner); confirmed at sprint planning |
| Owner | Product Owner (content); Scrum Master (process) |
| Exception rule | An item that is not ready may enter the sprint only as a time-boxed spike, with the Product Owner's agreement |

## 2. Criteria for User Stories

> 📝 **Guidance:** Adapt the list. The `Ref` column points to the related review perspective of the [sprint review checklist](../checklists/sprint-review-checklist.md) or a phase checklist.

| ID | Criterion | Mandatory | Ref |
|---|---|---|---|
| DOR-01 | The story is written in the [user story](user-story.md) format with a clear user, need, and benefit. | Yes | AGL-01 |
| DOR-02 | Acceptance criteria are written in Given/When/Then form and are testable. | Yes | AGL-02 |
| DOR-03 | The story traces to a requirement ID or product goal (e.g. FR-ORD-001, PG-01). | Yes | AGL-03 |
| DOR-04 | Non-functional tags (`perf`, `security`, `a11y`, `ops`, `data`) are set, and related acceptance criteria are added. | Yes | AGL-04 |
| DOR-05 | The story is estimated by the Developers and fits within one sprint (guideline: ≤ 8 points). | Yes | AGL-05 |
| DOR-06 | Dependencies (other teams, external systems, data, environments) are identified and available, or have a date. | Yes | AGL-06 |
| DOR-07 | UI stories have a wireframe or screen specification reference. | When applicable | AGL-01 |
| DOR-08 | API or interface changes have a draft specification (API spec, interface spec). | When applicable | AGL-06 |
| DOR-09 | Test data needs are known and can be prepared. | Yes | AGL-02 |
| DOR-10 | Open questions are answered, or are small enough to resolve during the sprint. | Yes | AGL-01 |

## 3. Criteria for Other Item Types

| Item type | Additional criteria |
|---|---|
| Enabler / technical story | Purpose explained in terms of the value it enables; done condition is observable (e.g. "pipeline deploys to staging in ≤ 15 min") |
| Spike | Question to answer, time box (e.g. 2 days), and expected output (decision, ADR, prototype) |
| Defect | Reproduction steps, expected vs actual result, severity per the [defect management guideline](../../management/templates/defect-management-guideline.md) |
| Operational improvement (from postmortem) | Link to the postmortem action and the incident ID |

## 4. Readiness Status in the Backlog

> 📝 **Guidance:** Keep about 1.5–2 sprints of ready items at the top of the product backlog. Report this number at sprint review.

| Measure | Target | Current |
|---|---|---|
| Ready items at the top of the backlog (points) | ≥ 1.5 × average velocity | |
| Items pulled into a sprint without meeting the DoR | 0 per sprint | |

## 5. Change Control of This Definition

Review this DoR at least every three retrospectives. Record changes in the revision history and tell stakeholders who write backlog items (e.g. business analysts, partner teams).
