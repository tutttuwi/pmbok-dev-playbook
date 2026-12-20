# Change Request

[English](change-request.md) | [日本語](change-request.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-CR-{{NNN}} |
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

## 1. Change Control Flow

> 📝 **Guidance:** Use one change request (CR) per change. A CR is needed for any change to an approved baseline (scope, schedule, cost) or to an approved deliverable after its phase gate. Corrections of defects that do not change requirements are handled as defects, not CRs.

```mermaid
flowchart TD
    A["Change identified<br/>(any stakeholder)"] --> B["CR raised and logged<br/>(PM, within 2 days)"]
    B --> C{"Baseline affected?"}
    C -->|"No"| D["Handle as defect, issue<br/>or clarification"]
    C -->|"Yes"| E["Impact analysis<br/>(scope, schedule, cost, quality, risk)"]
    E --> F{"Within PM authority?"}
    F -->|"Yes"| G["PM decision"]
    F -->|"No"| H["CCB review"]
    H --> I{"CCB decision"}
    I -->|"Escalate"| J["Steering committee"]
    J --> I
    I -->|"Rejected or deferred"| K["Notify requester<br/>and record reason"]
    I -->|"Approved"| L["Update baselines and plans<br/>(WBS, schedule, budget, RTM)"]
    G --> L
    L --> M["Implement and verify"]
    M --> N["Close CR"]
    K --> N
```

## 2. Request

> 📝 **Guidance:** Completed by the requester. Describe the business need, not only the solution.

| Item | Value |
|---|---|
| CR ID | CR-{{NNN}} |
| Title | {{TITLE}} |
| Requested by | {{NAME}}, {{ORGANIZATION}} |
| Date raised | YYYY-MM-DD |
| Change type | Scope addition / Scope reduction / Requirement change / Schedule / Budget / Technical / Other |
| Urgency | Normal / Urgent (decision needed by YYYY-MM-DD) |
| Affected baseline | Scope / Schedule / Cost |

### 2.1 Description of the change

{{DESCRIPTION}}

Example: Add CSV export of the order list screen (SCR-012) for monthly reconciliation by the accounting team.

### 2.2 Reason and business value

{{REASON}}

Example: Accounting currently re-keys 1,500 orders per month (approx. 20 hours). Export removes manual work and errors.

### 2.3 Consequence of not implementing

{{CONSEQUENCE}}

## 3. Impact Analysis

> 📝 **Guidance:** Completed by the PM with the Tech Lead, Test Lead, and Business Owner. Quantify wherever possible. Include impact on all affected deliverables, not only the code: requirements, design, tests, operations, and documentation.

| Dimension | Impact | Details |
|---|---|---|
| Scope | Medium | New function F-045; affects SCR-012, API-ORD-007, RTM |
| Schedule | +5 working days on non-critical path; no gate impact | Design 1 d, build 2 d, test 2 d |
| Cost | {{AMOUNT}} (8 person-days) | Funded from contingency reserve |
| Quality | Low | Regression on order list; add 6 test cases to IT and SIT |
| Risk | Low | Large exports could slow the screen; mitigate with a 10,000-row limit (new risk R-021) |
| Security | Low | Exported file contains personal data; apply existing download authorization |
| Operations | Low | No new batch; update user manual |

### 3.1 Affected deliverables

| Deliverable | Change needed | Owner |
|---|---|---|
| Requirements definition | Add F-045 | BO |
| Screen specification SCR-012 | Add export button and file layout | Architect |
| Requirements traceability matrix | Add trace rows | PM |
| Integration and system test specifications | Add cases | Test Lead |

### 3.2 Options considered

| Option | Description | Cost | Schedule | Recommendation |
|---|---|---|---|---|
| A | Implement in current release | 8 pd | +5 d | Recommended |
| B | Defer to release 2 | 0 now | 0 | Possible if budget is tight |
| C | Reject | 0 | 0 | Not recommended |

## 4. Decision (CCB)

| Item | Value |
|---|---|
| Decision | Approved / Approved with conditions / Rejected / Deferred / Escalated |
| Decided by | CCB / PM / Steering committee |
| Decision date | YYYY-MM-DD |
| Conditions | {{CONDITIONS}} |
| Reserve used | Contingency {{AMOUNT}} / Management {{AMOUNT}} |
| Reference | Meeting minutes {{MOM_ID}} |

| Role | Name | Vote / comment |
|---|---|---|
| Chair (PM) | | |
| Business Owner | | |
| Tech Lead | | |
| PMO / QA | | |

## 5. Implementation and Closure

| Step | Owner | Done on | Evidence |
|---|---|---|---|
| Baselines updated (WBS, schedule, budget) | PM | | Version numbers |
| Deliverables updated | Per 3.1 | | Links |
| Implemented and tested | Tech Lead / Test Lead | | Test report |
| Requester informed | PM | | |
| CR closed | PM | | |

## 6. Change Log Entry

| CR ID | Title | Raised | Decision | Decided on | Schedule impact | Cost impact | Status |
|---|---|---|---|---|---|---|---|
| CR-{{NNN}} | {{TITLE}} | YYYY-MM-DD | Approved | YYYY-MM-DD | +5 d | 8 pd | Implemented |
