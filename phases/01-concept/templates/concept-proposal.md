# Concept Proposal: {{PROJECT_NAME}}

[English](concept-proposal.md) | [日本語](concept-proposal.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-CON-001 |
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

## 1. Executive Summary

> 📝 **Guidance:** Summarize the proposal in 5-8 lines so that an executive can decide whether to read further: problem, proposed solution, expected benefit, rough cost and timeline, and the decision requested.

- **Problem:** {{ONE_SENTENCE_PROBLEM}}
- **Proposal:** {{ONE_SENTENCE_SOLUTION}}
- **Expected benefit:** {{KEY_BENEFIT_WITH_NUMBER}}
- **Rough cost / duration:** {{COST_RANGE}} / {{DURATION_RANGE}}
- **Decision requested:** Approve proceeding to business case and charter

## 2. Background and Problem Statement

> 📝 **Guidance:** Describe the current situation with facts and numbers. Avoid naming a solution here. State who is affected and what happens if nothing is done.

### 2.1 Current State

{{CURRENT_STATE_DESCRIPTION}}

### 2.2 Problems and Evidence

| # | Problem | Evidence (data) | Affected parties | Impact |
|---|---|---|---|---|
| P-01 | Order entry is manual and duplicated across two systems | 2,400 orders/month, 6 min each, 3% rekeying error rate | Sales admin, customers | 240 staff hours/month, delivery delays |

### 2.3 Cost of Inaction

{{WHAT_HAPPENS_IF_NOTHING_IS_DONE}}

## 3. Vision and Objectives

> 📝 **Guidance:** Objectives must be measurable outcomes with a baseline, a target, and a date. These become the success criteria in the project charter.

**Vision statement:** {{ONE_PARAGRAPH_VISION}}

| ID | Objective | Metric | Baseline | Target | By when |
|---|---|---|---|---|---|
| OBJ-01 | Shorten order processing | Average lead time from order to shipment instruction | 3 days | 4 hours | 6 months after release |

## 4. Scope Overview

> 📝 **Guidance:** Keep this at the level of business capabilities. Explicit out-of-scope items prevent scope creep later.

| In scope | Out of scope |
|---|---|
| Web order entry for corporate customers | Consumer (B2C) channel |
| Integration with existing ERP for inventory | Replacement of the ERP itself |

### 4.1 Context Diagram

```mermaid
flowchart LR
    Customer["Corporate customer"] --> System["{{SYSTEM_NAME}} (proposed)"]
    SalesAdmin["Sales admin staff"] --> System
    System --> ERP["ERP (existing)"]
    System --> Mail["Email service"]
```

## 5. Solution Options

> 📝 **Guidance:** Always include "do nothing" as a baseline. Score options with criteria agreed with the sponsor.

| Option | Description | Rough cost | Duration | Pros | Cons |
|---|---|---|---|---|---|
| A. Do nothing | Keep the manual process | 0 | - | No investment | Problems persist and grow |
| B. SaaS order portal | Configure an existing SaaS product | {{COST}} | 3-4 months | Fast, low build risk | Subscription cost, limited ERP fit |
| C. Custom development | Build on the company cloud platform | {{COST}} | 8-10 months | Full fit, reusable APIs | Higher cost and delivery risk |

### 5.1 Evaluation

| Criterion | Weight | A | B | C |
|---|---|---|---|---|
| Benefit achievement | 40% | 1 | 3 | 5 |
| Total cost of ownership (5 years) | 30% | 5 | 3 | 2 |
| Delivery risk | 20% | 5 | 4 | 2 |
| Strategic fit | 10% | 1 | 3 | 4 |
| **Weighted score** | 100% | | | |

**Recommended option:** {{OPTION}} because {{RATIONALE}}.

## 6. Rough Estimate

> 📝 **Guidance:** Use ranges, not single numbers. State the estimating method (analogy, parametric, expert judgment) and the confidence level.

| Item | Low | High | Basis |
|---|---|---|---|
| Initial cost (build) | | | Analogy with project {{REF}} |
| Annual run cost | | | Cloud and license quotes |
| Duration | | | |

## 7. Key Stakeholders

| Stakeholder | Role / interest | Expected involvement |
|---|---|---|
| Head of Sales | Sponsor candidate, owns benefit | Decision maker |
| IT Operations | Will operate the system | Review non-functional needs early |

## 8. Assumptions, Constraints, and Top Risks

| Type | Description |
|---|---|
| Assumption | ERP vendor provides an inventory API by {{DATE}} |
| Constraint | Must go live before the fiscal year start {{DATE}} |
| Risk | Business staff availability during requirements is limited |

## 9. Next Steps

| Step | Owner | Due |
|---|---|---|
| Prepare business case | {{NAME}} | YYYY-MM-DD |
| Draft project charter | {{NAME}} | YYYY-MM-DD |
