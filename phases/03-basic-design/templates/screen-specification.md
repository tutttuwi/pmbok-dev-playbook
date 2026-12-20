# Screen Specification: {{SYSTEM_NAME}}

[English](screen-specification.md) | [日本語](screen-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-BD-002 |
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

> 📝 **Guidance:** This document defines what users see and do: the screen list, transitions, layouts, items, actions, and messages. It is reviewed with users in a walkthrough. Wireframes may be kept in a design tool; link to them and keep the item definitions here as the source of truth. Do not describe internal processing (that belongs to detailed design).

### 1.1 Common UI Rules

| Rule | Description |
|---|---|
| Layout | Header (logo, user menu), side navigation, content area, footer |
| Date format | YYYY-MM-DD; time HH:mm (24-hour); time zone {{TZ}} |
| Required items | Marked with "*" and validated on submit and on blur |
| Accessibility | WCAG 2.2 AA; all actions available by keyboard |
| Session timeout | 30 minutes of inactivity; warning 2 minutes before |

## 2. Screen List

| Screen ID | Screen name | Actor / role | Function ID | Related requirements | Priority |
|---|---|---|---|---|---|
| SCR-001 | Login | All | - | NFR-SE-01 | Must |
| SCR-002 | Home (dashboard) | CUSTOMER, SALES_ADMIN | - | - | Must |
| SCR-010 | Order entry | CUSTOMER | F-01 | FR-001, FR-002 | Must |
| SCR-011 | Order confirmation | CUSTOMER | F-01 | FR-001 | Must |
| SCR-012 | Order complete | CUSTOMER | F-01 | FR-001 | Must |
| SCR-020 | Order history | CUSTOMER | F-04 | FR-010 | Must |
| SCR-030 | Approval queue | SALES_ADMIN | F-02 | FR-003 | Must |

## 3. Screen Transition Diagram

> 📝 **Guidance:** Show the main navigation and the conditions for each transition. Error and timeout transitions can be summarized in the common rules.

```mermaid
flowchart LR
    SCR001["SCR-001 Login"] -- "Authenticated" --> SCR002["SCR-002 Home"]
    SCR002 -- "New order" --> SCR010["SCR-010 Order entry"]
    SCR010 -- "Confirm" --> SCR011["SCR-011 Order confirmation"]
    SCR011 -- "Back" --> SCR010
    SCR011 -- "Submit" --> SCR012["SCR-012 Order complete"]
    SCR012 -- "Go to history" --> SCR020["SCR-020 Order history"]
    SCR002 -- "History" --> SCR020
    SCR002 -- "Approvals (SALES_ADMIN)" --> SCR030["SCR-030 Approval queue"]
    SCR002 -- "Logout" --> SCR001
```

## 4. Screen Details

> 📝 **Guidance:** Copy this section for each screen.

### 4.1 SCR-010 Order Entry

| Item | Value |
|---|---|
| Purpose | Customer selects products and quantities and enters delivery information |
| Entry from | SCR-002 (New order), SCR-011 (Back) |
| Access control | CUSTOMER role; only own company's addresses shown |
| Wireframe | {{LINK_TO_WIREFRAME}} |

#### 4.1.1 Layout

```text
+-------------------------------------------------------------+
| Header: logo | company name | user menu                     |
+-------------------------------------------------------------+
| Product search [__________] [Search]                        |
| +---------------------------------------------------------+ |
| | Code | Product name | Unit price | Stock | Qty  | [Del] | |
| +---------------------------------------------------------+ |
| Delivery address [v]   Requested date [YYYY-MM-DD]          |
| Remarks [_______________________________________]           |
|                                     Total: 99,999,999       |
|                        [Save draft]   [Confirm >]           |
+-------------------------------------------------------------+
```

#### 4.1.2 Item Definitions

| No | Item name | Type | I/O | Required | Format / length | Initial value | Validation | Source |
|---|---|---|---|---|---|---|---|---|
| 1 | Product search | Text box | I | No | Max 50 chars | Blank | - | - |
| 2 | Product code | Label | O | - | 10 alphanumeric | - | - | Product master |
| 3 | Quantity | Number box | I | Yes | 1-9,999 integer | 1 | 1 ≤ qty ≤ available stock | - |
| 4 | Delivery address | Select | I | Yes | - | Default address | Must belong to own company | Customer address |
| 5 | Requested date | Date picker | I | Yes | YYYY-MM-DD | Next business day | ≥ earliest ship date (BR-001) | Business calendar |
| 6 | Total | Label | O | - | Comma separated, tax incl. | 0 | - | Calculated |

#### 4.1.3 Actions

| Action | Trigger | Behavior | Next screen |
|---|---|---|---|
| Search | Search button | Show matching products with stock | Same |
| Confirm | Confirm button | Validate all items; on success show confirmation | SCR-011 |
| Save draft | Save draft button | Save without validation of stock | Same (message I-0101) |

#### 4.1.4 Messages

| Message ID | Type | Text | Condition |
|---|---|---|---|
| E-0101 | Error | Quantity exceeds available stock ({0}). | Qty > stock |
| W-0102 | Warning | Stock information is temporarily unavailable. | ERP timeout |
| I-0101 | Info | The order was saved as a draft. | Draft saved |

## 5. Report List

| Report ID | Name | Users | Format | Output timing |
|---|---|---|---|---|
| RP-001 | Daily order summary | SALES_ADMIN | CSV | Daily 01:30 (BAT-001) |

## 6. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-SCR-01 | {{ISSUE}} | {{NAME}} | YYYY-MM-DD |
