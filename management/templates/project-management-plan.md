# Project Management Plan

[English](project-management-plan.md) | [日本語](project-management-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-PMP-001 |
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

## 1. Introduction

> 📝 **Guidance:** State the purpose of this plan and how it relates to the project charter. The charter authorizes the project; this plan explains how it will be run. Keep this document short and link to subsidiary plans instead of copying them.

| Item | Value |
|---|---|
| Project name | {{PROJECT_NAME}} |
| Sponsor | {{SPONSOR}} |
| Project manager | {{PM_NAME}} |
| Project charter | {{LINK_TO_CHARTER}} |
| Planned period | YYYY-MM-DD to YYYY-MM-DD |
| Delivery approach | Predictive (waterfall) / Hybrid / Adaptive |

## 2. Project Overview

> 📝 **Guidance:** Summarize objectives, in-scope and out-of-scope items, and key success criteria in a few bullets. Details belong in the business case and requirements definition.

- Objective 1: {{OBJECTIVE}} (measured by {{KPI}})
- In scope: {{IN_SCOPE}}
- Out of scope: {{OUT_OF_SCOPE}}
- Key constraints: {{CONSTRAINTS}}
- Key assumptions: {{ASSUMPTIONS}}

## 3. Subsidiary Plans Index

> 📝 **Guidance:** List every plan that governs the project. A subsidiary plan may be a separate document or a section in this plan. Mark plans not used and explain why in section 8.

| # | Subsidiary plan | Performance domain | Document / location | Owner | Status |
|---|---|---|---|---|---|
| 1 | Scope management (WBS, scope baseline) | Scope | [WBS](wbs.md) | PM | Approved |
| 2 | Schedule management | Schedule | [Schedule](schedule.md) | PM | Approved |
| 3 | Cost and budget management | Finance | Section 4.3 of this plan | PM | Draft |
| 4 | Stakeholder engagement | Stakeholders | [Stakeholder register](stakeholder-register.md) | PM | Approved |
| 5 | Communication management | Stakeholders | [Communication plan](communication-plan.md) | PM | Approved |
| 6 | Resource management | Resources | [RACI matrix](raci-matrix.md), section 5 | PM | Draft |
| 7 | Risk management | Risk | [Risk register](risk-register.md) | PM | Approved |
| 8 | Quality management | Governance, Risk | [Quality management plan](quality-management-plan.md) | PMO/QA | Approved |
| 9 | Change management | Governance | Section 6 and [Change request](change-request.md) | PM | Approved |
| 10 | Procurement management | Finance, Resources | {{LINK_OR_N/A}} | PM | N/A |
| 11 | Configuration management | Governance | {{LINK}} | Tech Lead | Draft |

## 4. Baselines

> 📝 **Guidance:** A baseline is the approved version against which performance is measured. Record the version and approval date of each baseline. Baselines change only through an approved change request.

### 4.1 Scope baseline

| Element | Reference | Version | Approved on |
|---|---|---|---|
| Requirements definition | {{LINK}} | 1.0 | YYYY-MM-DD |
| WBS and WBS dictionary | [WBS](wbs.md) | 1.0 | YYYY-MM-DD |

### 4.2 Schedule baseline

| Milestone | Baseline date | Gate |
|---|---|---|
| Concept approved | YYYY-MM-DD | G0 |
| Requirements baseline | YYYY-MM-DD | G1 |
| Go-live | YYYY-MM-DD | G5 |

### 4.3 Cost baseline

| Category | Budget | Notes |
|---|---|---|
| Internal labor | {{AMOUNT}} | person-months x rate |
| External vendors | {{AMOUNT}} | |
| Infrastructure and licenses | {{AMOUNT}} | |
| Contingency reserve (PM controlled) | {{AMOUNT}} | e.g. 5-10% for identified risks |
| **Cost baseline total** | {{AMOUNT}} | |
| Management reserve (sponsor controlled) | {{AMOUNT}} | not part of the cost baseline |

## 5. Governance Structure

> 📝 **Guidance:** Show who decides what. Include the steering committee, change control board (CCB), PMO, and team structure. Name the decision rights in section 5.1.

```mermaid
flowchart TD
    SC["Steering Committee<br/>(Sponsor, Business Owner, IT Head)"]
    PMO["PMO / QA"]
    CCB["Change Control Board"]
    PM["Project Manager"]
    BO["Business Owner / Users"]
    TL["Architect / Tech Lead"]
    DEV["Development Team"]
    TST["Test Team"]
    OPS["Operations Team"]
    SEC["Security Team"]
    SC --> PM
    SC --> CCB
    PMO -.->|"assurance"| PM
    CCB -.->|"change decisions"| PM
    PM --> TL
    PM --> TST
    PM --> OPS
    BO -.->|"requirements, acceptance"| PM
    TL --> DEV
    SEC -.->|"security review"| TL
```

### 5.1 Decision rights

| Decision | Decided by | Escalation |
|---|---|---|
| Phase gate approval | Steering committee | Sponsor |
| Scope baseline change | CCB | Steering committee if > {{THRESHOLD}} |
| Use of contingency reserve | PM | CCB |
| Use of management reserve | Sponsor | — |
| Architecture decisions | Architect / Tech Lead (via ADR) | Steering committee for cost impact |

## 6. Change Control

> 📝 **Guidance:** Describe how change requests are raised, analyzed, decided, and implemented. Refer to the [Change request](change-request.md) template.

- Anyone may raise a change request; the PM logs it within 2 working days.
- Impact analysis is completed within 5 working days.
- The CCB meets weekly; urgent changes may be decided by e-mail with the sponsor's consent.

## 7. Monitoring and Reporting

| Mechanism | Frequency | Template |
|---|---|---|
| Status report | Weekly | [Status report](status-report.md) |
| Risk and issue review | Weekly | [Risk register](risk-register.md), [Issue log](issue-log.md) |
| Phase gate | Per gate | [Phase gate review record](phase-gate-review-record.md) |

## 8. Tailoring Decisions

> 📝 **Guidance:** Record how the standard playbook was adapted and why. Each decision should be approved at G0 or G1. See [Tailoring](../../docs/tailoring.md).

| # | Standard practice | Tailoring decision | Rationale | Approved by |
|---|---|---|---|---|
| 1 | Separate gates G1 and G2 | Combined into one gate | 4-month project, small team | Sponsor |
| 2 | Performance test as a separate phase | Kept | Peak load of 2,000 req/s is a key requirement | Steering committee |

## 9. Approval

| Role | Name | Date | Signature / Approval record |
|---|---|---|---|
| Sponsor | | | |
| Project manager | | | |
