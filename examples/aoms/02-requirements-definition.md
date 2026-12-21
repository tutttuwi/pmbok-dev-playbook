# Requirements Definition: AOMS — Aozora Online Order Management System (excerpt)

[English](02-requirements-definition.md) | [日本語](02-requirements-definition.ja.md)

> Filled-in example for the fictional AOMS project. Template: [requirements-definition.md](../../phases/02-requirements/templates/requirements-definition.md).

| Item | Value |
|---|---|
| Document ID | AOMS-REQ-001 |
| Version | 1.1 |
| Status | Approved |
| Author | Takahashi (PM), business analyst (Mirai Systems) |
| Reviewers | Watanabe (Architect), Kobayashi (QA lead), sales-admin SMEs (3) |
| Approver | Ito (Business owner, Head of Sales Administration) |
| Last updated | 2027-07-12 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-02-05 | Takahashi | Initial draft from workshops WS-1 to WS-3 |
| 0.9 | 2027-03-12 | Takahashi | Reflected review comments (27 findings, all closed) |
| 1.0 | 2027-03-26 | Takahashi | Baselined at G1 |
| 1.1 | 2027-07-12 | Takahashi | CR-003: cut-off moved from 15:00 to 17:00 (BR-001, FR-ORD-003) |

## 1. Introduction

### 1.1 Purpose and Scope

This document defines the functional requirements of AOMS, the web ordering system of Aozora Trading Co., Ltd. (fictional). Readers are the business owner, designers (Watanabe, Mirai Systems), and testers (Kobayashi). Scope: customer ordering, stock and shipment information, sales-admin review, user administration, and interfaces to ERP, the carrier, and e-mail. Non-functional requirements are in [AOMS-REQ-002](02-non-functional-requirements.md). This excerpt shows the main sections; screen and report lists are shortened.

### 1.2 Related Documents

| Document | ID / link |
|---|---|
| Project charter | [AOMS-CON-003](01-project-charter.md) |
| Non-functional requirements | [AOMS-REQ-002](02-non-functional-requirements.md) |
| Use case specifications | AOMS-REQ-003 (UC-01 Place order, UC-02 Reorder from history, UC-03 Track shipment) |
| Traceability matrix | AOMS-REQ-004 |

### 1.3 Terms and Abbreviations

| Term | Definition |
|---|---|
| Customer company | A contracted restaurant, hotel, or caterer (about 800 companies) |
| Customer user | A purchasing staff member of a customer company who logs in to AOMS |
| Cut-off | Latest time an order can be placed or changed for next-day delivery (17:00 after CR-003) |
| Exception order | An order that needs sales-admin review (credit limit, unusual quantity, discontinued item) |
| Favorites | A customer-defined list of products for quick reordering |

## 2. Business Overview

### 2.1 Business Objectives

| ID | Objective (from charter) | Metric / target |
|---|---|---|
| BEN-01 | Reduce manual order entry | 240 h/month → 40 h/month |
| BEN-02 | Reduce order errors | Error rate 3% → 0.5% |
| BEN-03 | Later order cut-off | 15:00 → 17:00 for next-day delivery |
| OBJ-04 | Customer adoption | 60% of orders online within 6 months of go-live |

### 2.2 System Context

```mermaid
flowchart LR
    Customer["Customer user"] -- "Order, change, tracking" --> Sys["AOMS"]
    Staff["Sales-admin staff"] -- "Review, correction" --> Sys
    Sys -- "Orders (IF-001)" --> ERP["ERP"]
    ERP -- "Stock (IF-002), customer master (IF-004)" --> Sys
    Sys -- "Shipment request, tracking (IF-003)" --> Carrier["Carrier shipping API (external)"]
    Sys -- "Order confirmation" --> Mail["E-mail service"]
```

### 2.3 To-Be Business Flow

```mermaid
flowchart LR
    subgraph Customer["Customer user"]
        C1["BF-01 Select products (search, history, favorites)"] --> C2["BF-02 Confirm order"]
        C6["BF-08 Track shipment"]
    end
    subgraph System["AOMS"]
        S1["BF-03 Check stock and cut-off"] --> S2["BF-04 Register order"]
        S2 --> S3["BF-05 Send order to ERP"]
        S3 --> S4["BF-07 Request shipment from carrier"]
    end
    subgraph Staff["Sales admin"]
        T1["BF-06 Review exception orders"]
    end
    C2 --> S1
    S2 -- "Exception" --> T1
    T1 --> S3
    S4 --> C6
```

## 3. Actors and User Groups

| Actor | Description | Estimated users | Access channel |
|---|---|---|---|
| Customer user | Purchasing staff of customer companies | About 2,400 (800 companies × 3) | Web (PC, tablet), internet |
| Customer company administrator | Manages users of its own company | About 800 | Web (PC), internet |
| Sales-admin staff | Reviews exception orders, supports customers | 40 | Web (PC), internal network |
| System administrator | IT Operations staff | 5 | Web (PC), internal network |

## 4. Functional Requirements

### 4.1 Function List

| ID | Function group | Requirement | Priority | Source | Business flow | Acceptance criterion |
|---|---|---|---|---|---|---|
| FR-ORD-001 | Order | The system shall allow a customer user to place an order with up to 100 line items for a chosen delivery date. | Must | WS-1 2027-02-03 | BF-01, BF-02 / UC-01 | An order with 100 lines is registered and an order number is shown; the 101st line is rejected with a message. |
| FR-ORD-002 | Order | The system shall allow a customer user to create an order from a past order or a favorites list and edit quantities before confirming. | Must | WS-1, customer interviews | BF-01 / UC-02 | Selecting a past order copies all still-available lines; discontinued items are flagged and excluded. |
| FR-ORD-003 | Order | The system shall accept next-day delivery orders only until the cut-off time (17:00 JST) and offer the following delivery date after it. | Must | Sales policy, CR-003 | BF-03 | At 16:59:59 next-day delivery is offered; at 17:00:00 the earliest date is the day after next. The cut-off time is configurable. |
| FR-ORD-004 | Order | The system shall allow a customer user to change quantities or cancel an order until the cut-off time of its delivery date. | Must | WS-2 2027-02-10 | BF-02 / UC-01 | Change before cut-off is sent to ERP as a revision; after cut-off the change and cancel buttons are disabled with an explanation. |
| FR-STK-001 | Stock | The system shall show stock availability (available / limited / out of stock) for each product before the order is confirmed. | Must | WS-1 | BF-03 | Status matches the ERP stock inquiry (IF-002) result at the time of display; "limited" is shown when stock is below the order quantity. |
| FR-SHP-001 | Shipment | The system shall show shipment status and the carrier tracking number for each order. | Must | Customer interviews | BF-08 / UC-03 | Status is updated within 15 minutes of a carrier status change. |
| FR-ADM-001 | Sales admin | The system shall route exception orders (over credit limit, quantity over 3× the 3-month average, restricted items) to a sales-admin review queue where staff can approve, correct, or reject them. | Must | Credit policy v3, WS-3 | BF-06 | An exception order appears in the queue within 1 minute; approval sends it to ERP; rejection notifies the customer by e-mail. |
| FR-USR-001 | User admin | The system shall allow a customer company administrator to add, disable, and set roles of users of their own company only. | Must | Security policy | - | An administrator cannot see or change users of another company. |

### 4.2 Business Rules

| ID | Rule | Related requirements |
|---|---|---|
| BR-001 | Orders placed by 17:00 (15:00 before CR-003) are delivered the next day; later orders are delivered the day after next. | FR-ORD-003 |
| BR-002 | Orders can be changed or cancelled only before the cut-off of their delivery date. | FR-ORD-004 |
| BR-003 | Exception orders are not sent to ERP until approved by sales admin. | FR-ADM-001 |
| BR-004 | Exact stock quantities are not disclosed to customers. | FR-STK-001 |

## 5. Data Requirements

| Entity | Key attributes | Volume (initial / growth) | Retention | Owner |
|---|---|---|---|---|
| Order | Order No., company, user, delivery date, status, total | 0 / about 26,000 per month | 7 years | Sales Administration |
| Order line | Product code, quantity, unit price | 0 / about 310,000 per month | 7 years | Sales Administration |
| Customer company | Customer code, name, credit limit, delivery address | 800 / +5% per year (from ERP, IF-004) | While contracted + 7 years | Sales Division |
| Customer user | Login ID, name, role, status | 2,400 / +10% per year | While active + 1 year | Customer company administrator |
| Shipment | Tracking number, carrier status, timestamps | 0 / about 26,000 per month | 7 years | Sales Administration |

## 6. External Interface Requirements

| ID | Counterpart | Direction | Data | Frequency / timing | Method (tentative) |
|---|---|---|---|---|---|
| IF-001 | ERP | Outbound | Confirmed, changed, and cancelled orders | Near real time (< 5 min) | Asynchronous message queue (see ADR-001) |
| IF-002 | ERP | Inbound | Stock availability | On demand | Synchronous API |
| IF-003 | Carrier (external company) | Both | Shipment request; tracking status | Per order; status polling every 10 min | Carrier REST API |
| IF-004 | ERP | Inbound | Customer master (companies, credit limits, addresses) | Daily batch 05:00 | File via managed transfer |
| IF-005 | E-mail service | Outbound | Order confirmation, rejection, invitation e-mails | Per event | SaaS API |

## 7. Screen and Report Requirements

| ID | Screen / report | Main users | Purpose | Priority |
|---|---|---|---|---|
| UI-001 | Order entry | Customer user | Enter and confirm orders | Must |
| UI-002 | Order history and favorites | Customer user | Reorder quickly | Must |
| UI-003 | Order detail (change / cancel, tracking) | Customer user | View, change, track an order | Must |
| UI-101 | Exception review queue | Sales admin | Approve, correct, reject exception orders | Must |
| UI-102 | Company and user administration | Customer admin, system admin | Manage users and roles | Must |
| RP-001 | Daily order summary | Sales admin | Monitor volume, online share, exceptions | Should |

## 8. Migration Requirements

| ID | Requirement | Priority |
|---|---|---|
| MG-001 | Customer companies shall be loaded from the ERP customer master before go-live. | Must |
| MG-002 | About 2,400 customer user accounts shall be created and invitation e-mails sent in waves from 2027-12-20. | Must |
| MG-003 | Favorites lists shall be created from each customer's top 30 products of the last 6 months. | Should |
| MG-004 | Historical orders are not migrated; customers see orders placed from go-live. | Won't (this time) |

## 9. Constraints and Assumptions

| Type | Description |
|---|---|
| Constraint | Runs on the company-approved cloud platform in Japan regions. |
| Constraint | ERP business logic is not changed; ERP team provides interface endpoints only. |
| Assumption | ERP team provides the order and stock interface specifications by 2027-04-30. |
| Assumption | Carrier provides API v3 and a test environment from 2027-09. |

## 10. Open Issues

| ID | Issue | Owner | Due | Status |
|---|---|---|---|---|
| OI-001 | Decide whether partial shipment is shown to customers | Ito | 2027-03-19 | Closed — shown per line |
| OI-002 | Cut-off by delivery area or one company-wide time | Sato | 2027-07-09 | Closed — one time, 17:00 (CR-003) |
| OI-003 | Whether customers can upload order CSV files | Ito | 2027-09-30 | Deferred to phase 2 |

## 11. Approval

| Role | Name | Date | Comment |
|---|---|---|---|
| Business owner | Ito | 2027-03-26 / 2027-07-12 | Approved (v1.0, v1.1) |
| Project manager | Takahashi | 2027-03-26 / 2027-07-12 | Approved (v1.0, v1.1) |
