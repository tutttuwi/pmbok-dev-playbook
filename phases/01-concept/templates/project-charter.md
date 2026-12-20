# Project Charter: {{PROJECT_NAME}}

[English](project-charter.md) | [日本語](project-charter.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-CON-003 |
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

## 1. Project Overview

> 📝 **Guidance:** The charter formally authorizes the project and gives the PM authority to use organizational resources. Keep it short (3-6 pages). Details belong in the [project management plan](../../../management/templates/project-management-plan.md).

| Item | Value |
|---|---|
| Project name | {{PROJECT_NAME}} |
| Project ID | {{PROJECT}} |
| Sponsor | {{SPONSOR_NAME}}, {{TITLE}} |
| Project manager | {{PM_NAME}} |
| Related documents | [Concept proposal](concept-proposal.md), [Business case](business-case.md) |

## 2. Purpose and Justification

{{WHY_THIS_PROJECT_EXISTS}}

## 3. Measurable Objectives and Success Criteria

> 📝 **Guidance:** Use the objectives from the concept proposal. Separate project success (delivered on time, budget, quality) from product success (benefits realized).

| ID | Objective | Success criterion | Measured by | When |
|---|---|---|---|---|
| OBJ-01 | Shorten order processing | Average lead time ≤ 4 hours | Order system logs | Release + 6 months |
| PS-01 | Deliver within budget | Actual cost ≤ approved budget incl. contingency | Cost report | Project closure |

## 4. High-Level Scope

| In scope | Out of scope |
|---|---|
| {{IN_SCOPE_ITEM}} | {{OUT_OF_SCOPE_ITEM}} |

### 4.1 High-Level Requirements

| ID | Requirement |
|---|---|
| HLR-01 | Corporate customers can place and track orders online 24/7 |
| HLR-02 | Orders are passed to ERP without manual rekeying |

## 5. Milestones

> 📝 **Guidance:** List the phase gates and key external dates. Dates are targets with the confidence level of this phase; they are baselined in the project management plan.

```mermaid
gantt
    title Milestone overview
    dateFormat YYYY-MM-DD
    section Gates
    Charter approved            :milestone, m1, 2026-01-15, 0d
    Requirements baseline       :milestone, m2, 2026-03-31, 0d
    Basic design approved       :milestone, m3, 2026-05-31, 0d
    System test complete        :milestone, m4, 2026-10-31, 0d
    Go-live                     :milestone, m5, 2026-11-30, 0d
```

| Milestone | Target date | Gate owner |
|---|---|---|
| Charter approved | YYYY-MM-DD | Sponsor |
| Go-live | YYYY-MM-DD | Sponsor |

## 6. Budget

| Item | Amount |
|---|---|
| Approved budget (excl. contingency) | {{AMOUNT}} |
| Contingency reserve (PM-controlled) | {{AMOUNT}} |
| Management reserve (sponsor-controlled) | {{AMOUNT}} |

## 7. Assumptions and Constraints

| Type | Description |
|---|---|
| Assumption | Business subject-matter experts are available 50% during requirements |
| Constraint | Data must be stored in {{REGION}} due to regulation |

## 8. High-Level Risks

| ID | Risk | Owner |
|---|---|---|
| R-01 | {{RISK}} | {{NAME}} |

## 9. Key Stakeholders

| Name / group | Role | Interest / expectation |
|---|---|---|
| {{NAME}} | Sponsor | Benefit realization, budget |
| Sales admin team | Primary users | Less manual work |
| IT Operations | Operator | Stable, monitorable system |

## 10. Governance and PM Authority

> 📝 **Guidance:** Make decision rights explicit. Ambiguity here is a frequent cause of delays.

| Decision | PM | Steering committee | Sponsor |
|---|---|---|---|
| Staffing within approved budget | Decides | Informed | - |
| Use of contingency reserve | Decides up to {{AMOUNT}} | Approves above | - |
| Scope change affecting milestones | Proposes | Approves | Informed |
| Use of management reserve / budget increase | Proposes | Recommends | Approves |

```mermaid
flowchart TD
    Sponsor["Sponsor"] --> SC["Steering committee (monthly)"]
    SC --> PM["Project manager"]
    PMO["PMO / QA"] -.->|"assurance"| SC
    PM --> Biz["Business team lead"]
    PM --> Tech["Architect / Tech lead"]
    PM --> Test["Test lead"]
    PM --> Ops["Operations lead"]
```

## 11. Exit Criteria (Project Closure)

- All deliverables accepted by the business owner.
- Operations handover completed and accepted by Ops.
- [Project closure report](../../../management/templates/project-closure-report.md) and [lessons learned](../../../management/templates/lessons-learned.md) approved.

## 12. Approval

| Role | Name | Signature / approval record | Date |
|---|---|---|---|
| Sponsor | | | |
| Project manager | | | |
