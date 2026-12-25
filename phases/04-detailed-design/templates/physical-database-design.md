# Physical Database Design: {{DATABASE_NAME}}

[English](physical-database-design.md) | [日本語](physical-database-design.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DD-003 |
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

> 📝 **Guidance:** This document maps the logical data model from basic design to a concrete DBMS. The migration scripts in the repository (for example `db/migrations/`) are the executable source of truth; this document records the design decisions behind them.

## 1. Database Overview

| Item | Value |
|---|---|
| DBMS and version | PostgreSQL 16 (example) |
| Logical model reference | {{PROJECT}}-BD-004 Data model |
| Schemas | `app` (application), `audit` (audit trail), `batch` (work tables) |
| Character set / collation | UTF-8 / `C` for codes, `ja-x-icu` for names |
| Time zone | UTC stored, converted at presentation |
| Migration tool | Flyway / Liquibase / framework migrations (example) |

## 2. Naming Conventions

| Object | Rule | Example |
|---|---|---|
| Table | snake_case, plural | `orders`, `order_lines` |
| Column | snake_case | `customer_id`, `created_at` |
| Primary key | `pk_<table>` | `pk_orders` |
| Foreign key | `fk_<table>_<ref_table>` | `fk_order_lines_orders` |
| Index | `ix_<table>_<columns>` | `ix_orders_customer_id_ordered_at` |
| Unique constraint | `uq_<table>_<columns>` | `uq_customers_email` |

## 3. Entity Relationship Diagram

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_LINES : contains
    PRODUCTS ||--o{ ORDER_LINES : "is ordered in"
    CUSTOMERS {
        uuid id PK
        varchar email UK
        varchar name
        timestamptz created_at
    }
    ORDERS {
        uuid id PK
        uuid customer_id FK
        varchar status
        numeric total_amount
        timestamptz ordered_at
        int version
    }
    ORDER_LINES {
        uuid order_id PK, FK
        int line_no PK
        varchar product_id FK
        int quantity
        numeric unit_price
    }
    PRODUCTS {
        varchar id PK
        varchar name
        numeric price
    }
```

## 4. Table Definitions

### 4.1 `orders`

| No. | Column | Data type | Null | Default | Constraint | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | `uuid` | No | `gen_random_uuid()` | PK | Order ID |
| 2 | `customer_id` | `uuid` | No | | FK → `customers.id` | Ordering customer |
| 3 | `status` | `varchar(20)` | No | `'DRAFT'` | CHECK in (`DRAFT`, `CONFIRMED`, `SHIPPED`, `CANCELLED`) | Order status |
| 4 | `total_amount` | `numeric(12,0)` | No | `0` | CHECK `>= 0` | Total including tax (JPY) |
| 5 | `ordered_at` | `timestamptz` | No | `now()` | | Order timestamp, partition key |
| 6 | `version` | `integer` | No | `0` | | Optimistic lock |
| 7 | `created_at` / `updated_at` | `timestamptz` | No | `now()` | | Audit columns |

> 📝 **Guidance:** Use exact numeric types for money. Avoid `float`. State the unit (currency, time zone) in the description.

## 5. Index Design

> 📝 **Guidance:** Derive each index from a concrete query. Record the query, the expected frequency, and the selectivity. Every extra index slows writes.

| Index | Table | Columns | Type | Query / reason | Frequency |
|---|---|---|---|---|---|
| `ix_orders_customer_id_ordered_at` | `orders` | `customer_id`, `ordered_at DESC` | B-tree | Order history per customer (API-ORD-003) | 50 rps peak |
| `ix_orders_status_partial` | `orders` | `status` WHERE `status = 'CONFIRMED'` | Partial B-tree | Shipping batch pick-up | Every 10 min |
| `fk` index on `order_lines.product_id` | `order_lines` | `product_id` | B-tree | FK join and delete check | Low |

## 6. Volume Estimation and Partitioning

| Table | Initial rows | Growth / month | Row size | 5-year size | Retention |
|---|---|---|---|---|---|
| `orders` | 2,000,000 | 300,000 | 200 B | ~4 GB | 7 years (legal) |
| `order_lines` | 6,000,000 | 900,000 | 120 B | ~7 GB | 7 years |

| Table | Strategy | Key | Unit | Maintenance |
|---|---|---|---|---|
| `orders` | Range partitioning | `ordered_at` | Monthly | Create next 3 months in advance by batch; detach and archive partitions older than 7 years |

## 7. Constraints and Integrity

- Referential integrity is enforced by foreign keys, except for cross-service references (store IDs only).
- Business uniqueness (for example email) is enforced by unique constraints, not only by application code.
- `ON DELETE` behavior: `RESTRICT` by default; `CASCADE` only for pure child tables such as `order_lines`.
- Soft delete vs. hard delete policy: {{POLICY}}. Personal data deletion requests are handled by {{PROCESS}}.

## 8. Security and Data Protection

| Item | Design |
|---|---|
| Access accounts | Separate roles: migration owner, application (DML only), read-only reporting |
| Encryption | Storage encryption at rest; column-level encryption for `{{SENSITIVE_COLUMNS}}` |
| Masking | Personal data masked in non-production copies |
| Audit | DDL and privileged access logged; data change history in `audit` schema |

## 9. Migration Strategy

| Topic | Rule |
|---|---|
| Versioning | One forward migration file per change, applied in order; never edit an applied migration |
| Rollback | Prefer forward fixes; provide a tested down script for risky changes |
| Zero-downtime changes | Expand and contract: add nullable column → backfill → switch code → add constraint → drop old column in a later release |
| Large data changes | Run backfills in batches (for example 10,000 rows per commit) outside peak hours |
| Verification | Migrations run in CI against an empty database and against a production-size copy before release |
| Initial data | Master data loaded by versioned seed scripts; data migration from legacy covered by a separate plan |

```mermaid
flowchart LR
    A["Add nullable column<br/>(release N)"] --> B["Backfill in batches"]
    B --> C["Application writes<br/>both columns"]
    C --> D["Switch reads to<br/>new column (N+1)"]
    D --> E["Add NOT NULL<br/>constraint"]
    E --> F["Drop old column<br/>(N+2)"]
```

## 10. Backup and Recovery

| Item | Value |
|---|---|
| Backup method | Daily full + continuous WAL archiving |
| RPO / RTO | 5 min / 1 h (from non-functional requirements) |
| Restore test | Quarterly, results recorded |

## 11. Open Issues

| No. | Issue | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Confirm the retention period for cancelled orders | Business Owner | YYYY-MM-DD | Open |
