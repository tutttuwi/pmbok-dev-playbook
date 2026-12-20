# Logical Data Model: {{SYSTEM_NAME}}

[English](data-model.md) | [日本語](data-model.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-BD-004 |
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

> 📝 **Guidance:** The logical data model describes business entities, their attributes, and relationships independently of a specific DBMS. Model business concepts, not screens. Physical aspects (table names, indexes, partitioning, data types of a specific DBMS) are defined in the physical database design during detailed design.

### 1.1 Modeling Conventions

| Item | Convention |
|---|---|
| Notation | Crow's foot (Mermaid `erDiagram`) |
| Entity names | Singular, UPPER_SNAKE_CASE (e.g. ORDER_LINE) |
| Attribute names | lower_snake_case; same name for the same meaning across entities |
| Keys | PK = primary key, FK = foreign key, UK = unique key |
| Common attributes | created_at, created_by, updated_at, updated_by, version (optimistic lock) on all transactional entities |

## 2. Entity List

| Entity ID | Entity | Description | Type | Estimated rows (initial / annual growth) | Retention | Data owner |
|---|---|---|---|---|---|---|
| ENT-CUSTOMER | CUSTOMER | Contracted corporate customer | Master | 3,000 / +5% | Contract + 5 years | Sales |
| ENT-ADDRESS | DELIVERY_ADDRESS | Customer's delivery locations | Master | 9,000 / +5% | Same as customer | Sales |
| ENT-USER | CUSTOMER_USER | Login user of a customer | Master | 6,000 / +10% | Until deleted + 1 year | Sales |
| ENT-PRODUCT | PRODUCT | Sellable product (copied from ERP) | Master | 20,000 / +3% | While active | ERP |
| ENT-ORDER | ORDER | Order header | Transaction | 30,000 / +360,000 | 7 years | Sales |
| ENT-ORDERLINE | ORDER_LINE | Order line item | Transaction | 150,000 / +1.8 million | 7 years | Sales |
| ENT-APPROVAL | APPROVAL | Approval of exception orders | Transaction | - / +12,000 | 7 years | Sales |

## 3. Entity Relationship Diagram

```mermaid
erDiagram
    CUSTOMER ||--o{ DELIVERY_ADDRESS : "has"
    CUSTOMER ||--o{ CUSTOMER_USER : "employs"
    CUSTOMER ||--o{ ORDER : "places"
    CUSTOMER_USER ||--o{ ORDER : "enters"
    DELIVERY_ADDRESS ||--o{ ORDER : "ships to"
    ORDER ||--|{ ORDER_LINE : "contains"
    PRODUCT ||--o{ ORDER_LINE : "is ordered in"
    ORDER ||--o| APPROVAL : "may require"

    CUSTOMER {
        string customer_code PK
        string name
        string erp_code UK
        decimal credit_limit
        string status
    }
    DELIVERY_ADDRESS {
        string address_id PK
        string customer_code FK
        string postal_code
        string address
        boolean is_default
    }
    CUSTOMER_USER {
        string user_id PK
        string customer_code FK
        string email UK
        string role
    }
    PRODUCT {
        string product_code PK
        string name
        decimal unit_price
        string status
    }
    ORDER {
        string order_no PK
        string customer_code FK
        string user_id FK
        string address_id FK
        datetime ordered_at
        date requested_date
        string status
        decimal total_amount
        string erp_order_no
        int version
    }
    ORDER_LINE {
        string order_no PK, FK
        int line_no PK
        string product_code FK
        int quantity
        decimal unit_price
    }
    APPROVAL {
        string approval_id PK
        string order_no FK
        string approver_id
        string result
        datetime decided_at
    }
```

## 4. Entity Definitions

> 📝 **Guidance:** Copy this table for each entity. Record business meaning, domain (allowed values), and derivation rules — information that the ER diagram does not show.

### 4.1 ORDER

| No | Attribute | Logical name | Key | Domain / type | Required | Description / rule |
|---|---|---|---|---|---|---|
| 1 | order_no | Order number | PK | Code: `ORD` + 9 digits | Yes | Assigned on registration; never reused |
| 2 | customer_code | Customer code | FK | Code (8) | Yes | Must be an active customer |
| 3 | ordered_at | Order timestamp | | Timestamp with time zone | Yes | Server time at submission |
| 4 | status | Order status | | Code: ORDER_STATUS | Yes | See code definitions |
| 5 | total_amount | Total amount | | Amount (12,0), tax included | Yes | Sum of lines; rounding per tax rule |
| 6 | erp_order_no | ERP order number | | Code (15) | No | Set after IF-001 succeeds |
| 7 | version | Version | | Integer | Yes | Optimistic locking |

## 5. Code Definitions

| Code type | Value | Name | Description |
|---|---|---|---|
| ORDER_STATUS | 10 | Draft | Saved, not submitted |
| ORDER_STATUS | 20 | Pending approval | Over credit limit |
| ORDER_STATUS | 30 | Confirmed | Accepted; waiting for ERP |
| ORDER_STATUS | 40 | Shipped | Shipped by ERP |
| ORDER_STATUS | 90 | Cancelled | Cancelled by customer or staff |

## 6. Data Lifecycle and CRUD Matrix

> 📝 **Guidance:** The CRUD matrix shows which function creates, reads, updates, or deletes each entity. It reveals missing functions (e.g. no one updates an entity) and ownership conflicts.

| Function / entity | CUSTOMER | PRODUCT | ORDER | ORDER_LINE | APPROVAL |
|---|---|---|---|---|---|
| F-01 Order registration | R | R | C | C | - |
| F-02 Order approval | R | - | RU | R | C |
| F-03 Daily order summary | R | R | R | R | R |
| BAT product master load (IF-003) | - | CU | - | - | - |
| BAT data purge (7 years) | - | - | D | D | D |

## 7. Data Classification

| Entity / attribute | Classification | Handling |
|---|---|---|
| CUSTOMER_USER.email | Personal data | Encrypt at rest; mask in non-production |
| CUSTOMER.credit_limit | Confidential | Visible to SALES_ADMIN only |

## 8. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-DM-01 | {{ISSUE}} | {{NAME}} | YYYY-MM-DD |
