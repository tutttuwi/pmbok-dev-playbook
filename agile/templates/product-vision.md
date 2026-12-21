# Product Vision: {{PRODUCT_NAME}}

[English](product-vision.md) | [日本語](product-vision.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-VIS-001 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | {{PRODUCT_OWNER}} |
| Reviewers | |
| Approver | {{SPONSOR}} |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Vision Statement

> 📝 **Guidance:** One or two sentences that the whole team can repeat from memory. Use the elevator-pitch form below. The vision should stay stable across releases; if it changes, the business case probably needs review at a gate.

For **{{TARGET_USERS}}** who **{{NEED_OR_PROBLEM}}**, **{{PRODUCT_NAME}}** is a **{{PRODUCT_CATEGORY}}** that **{{KEY_BENEFIT}}**. Unlike **{{CURRENT_ALTERNATIVE}}**, our product **{{PRIMARY_DIFFERENTIATOR}}**.

Example: For restaurant buyers who order supplies by fax and phone, the online ordering service is a self-service web application that lets them order, reorder, and track deliveries at any time. Unlike today's fax ordering, it confirms stock and the delivery date immediately.

## 2. Target Users and Stakeholders

> 📝 **Guidance:** List user groups (personas) and the stakeholders who influence the product. Link to the [stakeholder register](../../management/templates/stakeholder-register.md).

| ID | User group / persona | Goals | Pain points today | Size |
|---|---|---|---|---|
| P-01 | Restaurant buyer | Order quickly before the cut-off time | Fax errors, no stock information | ~800 companies |
| P-02 | | | | |

## 3. Problem and Value

> 📝 **Guidance:** State the problem in measurable terms and the value the product creates. Keep the link to the [business case](../../phases/01-concept/templates/business-case.md): each goal here should trace to a benefit ID.

| Item | Description |
|---|---|
| Problem | Example: 240 hours per month of manual order entry; 3% entry error rate |
| Value for users | |
| Value for the organization | |
| Business case reference | {{PROJECT}}-BC-001 |

## 4. Product Goals and Measures of Success

> 📝 **Guidance:** Goals are outcomes, not features. Each goal has a measure, a baseline, a target, and a date. The Product Owner uses these goals to order the product backlog.

| ID | Product goal | Measure | Baseline | Target | By | Benefit ID |
|---|---|---|---|---|---|---|
| PG-01 | Reduce manual order entry | Hours of manual entry per month | 240 h | 40 h | Go-live + 6 months | BEN-01 |
| PG-02 | | | | | | |

## 5. Scope Boundaries

> 📝 **Guidance:** Make explicit what the product will not do in this horizon. This prevents scope creep without blocking learning. Out-of-scope items can return through the product backlog.

| In scope (this horizon) | Out of scope (this horizon) |
|---|---|
| Example: Online ordering for existing customers | Example: New customer self-registration |
| | |

## 6. Constraints and Key Non-Functional Requirements

> 📝 **Guidance:** List the constraints the team must respect in every sprint (budget, dates, regulation, platforms) and the NFRs that will become Definition of Done items. Link to the [non-functional requirements](../../phases/02-requirements/templates/non-functional-requirements.md) when they exist.

| Type | Constraint / NFR | Source | Becomes DoD item? |
|---|---|---|---|
| Performance | Order submit API p95 ≤ 1.0 s at peak | NFR | Yes (sprint smoke, release load test) |
| Security | | | |
| Regulation | | | |

## 7. Release Roadmap

> 📝 **Guidance:** Outline the releases at goal level, not as a feature list. Dates are forecasts; update them from the [release burnup](release-burnup.md). Do not put colons inside Gantt task names.

| Release | Goal | Target window | Key product goals | Gate |
|---|---|---|---|---|
| R1 (MVP) | Core ordering for pilot customers | YYYY-MM | PG-01 | G5 for R1 |
| R2 | | | | |

```mermaid
gantt
    title Release roadmap (forecast)
    dateFormat YYYY-MM-DD
    section Discovery
    Product vision and initial backlog :a1, 2027-01-11, 3w
    Sprint 0 architecture runway       :a2, after a1, 2w
    section Release 1
    Sprints 1 to 4                     :b1, after a2, 8w
    Release hardening and go-live      :b2, after b1, 3w
    section Release 2
    Sprints 5 to 8                     :c1, after b2, 8w
```

## 8. Assumptions, Risks, and Open Questions

> 📝 **Guidance:** Record assumptions to validate early (as spikes or experiments) and the top risks. Major risks go to the [risk register](../../management/templates/risk-register.md).

| ID | Type | Description | How we will validate / mitigate | Owner |
|---|---|---|---|---|
| A-01 | Assumption | Customers are willing to switch from fax | Pilot with 20 customers in R1 | Product Owner |
| R-01 | Risk | | | |

## 9. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| Sponsor | | YYYY-MM-DD | Approved / Rejected |
| Product Owner | | YYYY-MM-DD | |
