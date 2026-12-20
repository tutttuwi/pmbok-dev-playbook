# Detailed Design Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the detailed design document, API specification, physical database design, and batch job design. Record `OK`, `NG`, or `N/A` in the Result column. Give a reason for every `N/A`. See the [review process](../../../docs/review-process.md) for severity definitions.

## 1. Completeness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-01 | Every function, screen, and interface in the basic design has a corresponding detailed design element. | Must | | |
| DD-02 | Module structure, layer assignment, and allowed dependencies are defined for every component. | Must | | |
| DD-03 | Normal, alternative, and error flows are described for each use case or API. | Must | | |
| DD-04 | Every error has a code, HTTP status (or return code), message key, and retry policy. | Must | | |
| DD-05 | Open issues are listed with an owner and due date; none block implementation. | Must | | |

## 2. Correctness and Consistency

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-06 | Business rules in the processing logic match the requirements definition (rule IDs cited). | Must | | |
| DD-07 | Class responsibilities do not overlap, and each class states its invariants. | Should | | |
| DD-08 | State transitions cover all states and forbid undefined transitions. | Must | | |
| DD-09 | Names (entities, columns, API fields) are consistent across class design, API, and database. | Must | | |
| DD-10 | Calculations specify precision, rounding, and currency or time zone. | Must | | |
| DD-11 | There are no cyclic dependencies between modules or packages. | Must | | |

## 3. API Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-12 | The OpenAPI (or IDL) file exists in the repository, passes lint, and is treated as the source of truth. | Must | | |
| DD-13 | Authentication, authorization scope, and data classification are defined per endpoint. | Must | | |
| DD-14 | Pagination, filtering limits, and maximum payload sizes are defined. | Must | | |
| DD-15 | Create operations that can be retried support idempotency (for example an idempotency key). | Must | | |
| DD-16 | The error response format is common and leaks no internal details. | Must | | |
| DD-17 | Versioning and backward-compatibility rules are stated, and breaking changes are identified. | Should | | |

## 4. Database Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-18 | Every table has a primary key, appropriate NOT NULL, CHECK, unique, and foreign key constraints. | Must | | |
| DD-19 | Data types match the domain (exact numeric for money, time zone aware timestamps). | Must | | |
| DD-20 | Each index is justified by a documented query, and no obviously redundant indexes exist. | Must | | |
| DD-21 | Volume estimates, growth, and retention are documented; partitioning is designed where needed. | Should | | |
| DD-22 | Migration scripts follow the expand-and-contract approach for changes to live tables. | Must | | |
| DD-23 | Concurrency control (optimistic or pessimistic locking) is defined for updated entities. | Must | | |

## 5. Batch Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-24 | The job flow, predecessors, successors, schedule, and deadline are defined. | Must | | |
| DD-25 | Every job defines its restart or rerun method and operator procedure. | Must | | |
| DD-26 | Jobs are idempotent and use a business date parameter instead of the system clock. | Must | | |
| DD-27 | Commit unit and impact on concurrent online processing are considered. | Should | | |
| DD-28 | Input, output, skipped, and error counts can be reconciled from logs. | Should | | |

## 6. Security

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-29 | Input validation is performed at every trust boundary (API, file import, message consumer). | Must | | |
| DD-30 | Authorization checks are designed at the object level, not only at the endpoint level. | Must | | |
| DD-31 | Personal and secret data are identified, encrypted where required, and excluded from logs. | Must | | |
| DD-32 | Database accounts follow least privilege (separate migration and application roles). | Should | | |

## 7. Non-Functional Requirements and Operability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-33 | Performance targets from the non-functional requirements are allocated to APIs and batches. | Must | | |
| DD-34 | Timeouts, retries with backoff, and circuit breaking are defined for external calls. | Must | | |
| DD-35 | Logging, metrics, and correlation IDs are designed to support incident investigation. | Should | | |
| DD-36 | Configuration values are externalized, and nothing environment-specific is hard-coded. | Should | | |

## 8. Traceability, Testability, and Maintainability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| DD-37 | The traceability matrix links requirements, basic design, and detailed design elements. | Must | | |
| DD-38 | Each component can be unit tested in isolation (dependencies injected or replaceable). | Should | | |
| DD-39 | Integration points and required stubs for the integration test are identified. | Should | | |
| DD-40 | Common logic is placed in shared components rather than duplicated. | Should | | |
| DD-41 | Design decisions with alternatives considered are recorded as ADRs. | Should | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Review type | Peer review / Inspection |
| Reviewers | |
| Scope (documents and versions) | |
| Review effort (person-hours) | |
| Defects — Critical / High / Medium / Low | 0 / 0 / 0 / 0 |
| Decision | Approved / Approved with conditions / Re-review required |
| Conditions and follow-up | |
