# Use Case Specification: {{USE_CASE_NAME}}

[English](use-case-specification.md) | [日本語](use-case-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REQ-003-{{UC_NO}} |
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

## 1. Use Case Overview

> 📝 **Guidance:** Write one file per use case, or one file per function group containing several use cases. Describe the interaction from the user's point of view and avoid UI details (button colors, layouts) — those belong to the screen specification in basic design.

| Item | Value |
|---|---|
| Use case ID | UC-{{NO}} |
| Name | Place an order |
| Primary actor | Corporate customer |
| Secondary actors | ERP, Email service |
| Goal | The customer's order is registered and confirmed |
| Trigger | The customer selects "New order" |
| Priority | Must |
| Frequency | 1,500 times per day (peak 200 per hour) |
| Related requirements | FR-001, FR-002, FR-003 |

## 2. Use Case Diagram

```mermaid
flowchart LR
    Customer["Corporate customer"] --> UC1(["UC-01 Place an order"])
    Customer --> UC2(["UC-02 Track order status"])
    Staff["Sales admin staff"] --> UC3(["UC-03 Approve exception order"])
    UC1 -.->|"include"| UC4(["UC-04 Check stock"])
    UC4 --> ERP["ERP"]
    UC1 -.->|"extend: over credit limit"| UC3
```

## 3. Preconditions

- The customer is authenticated.
- The customer's account is active and has a credit limit.

## 4. Postconditions

| Outcome | Postcondition |
|---|---|
| Success | The order is stored with status "Confirmed" and sent to ERP; a confirmation email is sent. |
| Failure | No order is stored; the customer is informed of the reason. |

## 5. Main Success Scenario

> 📝 **Guidance:** Number steps and alternate between actor and system. Keep 5-12 steps; split the use case if it is longer.

| Step | Actor / System | Action |
|---|---|---|
| 1 | Customer | Selects "New order". |
| 2 | System | Displays the product search. |
| 3 | Customer | Adds products and quantities to the order. |
| 4 | System | Checks stock for each line via ERP (UC-04) and shows available quantity and price. |
| 5 | Customer | Enters the delivery address and requested delivery date, and submits. |
| 6 | System | Validates the order against business rules (BR-001) and the credit limit. |
| 7 | System | Registers the order, assigns an order number, and shows the confirmation. |
| 8 | System | Sends the order to ERP and sends a confirmation email. |

## 6. Alternative and Exception Flows

| ID | Branch at step | Condition | Flow |
|---|---|---|---|
| A1 | 4 | Insufficient stock | System shows available quantity; customer adjusts quantity or removes the line; return to step 3. |
| A2 | 6 | Credit limit exceeded | System registers the order as "Pending approval" and notifies sales admin (UC-03); use case ends. |
| E1 | 4 | ERP does not respond within 5 s | System shows "stock temporarily unavailable" and allows saving as draft; use case ends. |
| E2 | 8 | ERP transmission fails | System keeps the order and retries; after 3 failures, alerts Ops. Customer sees "Confirmed". |

## 7. State Transition of the Main Entity

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Confirmed: Submit (within credit)
    Draft --> PendingApproval: Submit (over credit)
    PendingApproval --> Confirmed: Approved
    PendingApproval --> Rejected: Rejected
    Confirmed --> Shipped: ERP ships
    Confirmed --> Cancelled: Customer cancels before 15:00
    Shipped --> [*]
    Rejected --> [*]
    Cancelled --> [*]
```

## 8. Business Rules and Data

| Ref | Description |
|---|---|
| BR-001 | Orders placed after 15:00 are shipped the next business day. |
| Data | Order header, order lines, customer, product |

## 9. Non-Functional Notes

| Item | Requirement |
|---|---|
| Response time | Steps 4 and 7: p95 ≤ 2 s (see NFR-PE-01) |
| Audit | Order registration and approval are audit-logged (NFR-SE-04) |

## 10. Acceptance Scenarios

> 📝 **Guidance:** Write acceptance scenarios in Given / When / Then form. They become the basis for system integration test and user acceptance test cases.

| ID | Given | When | Then |
|---|---|---|---|
| AC-01 | A customer with sufficient credit and stock | They submit an order of 3 lines | The order is "Confirmed" and an email arrives within 5 minutes |
| AC-02 | A customer whose order exceeds the credit limit | They submit the order | The order is "Pending approval" and appears in the sales admin queue |

## 11. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-UC-01 | Is cancellation allowed after ERP transmission? | {{NAME}} | YYYY-MM-DD |
