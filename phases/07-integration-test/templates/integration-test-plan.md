# Integration Test Plan

[English](integration-test-plan.md) | [日本語](integration-test-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-ITP-001 |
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

### 1.1 Purpose

This plan defines how the internal components of {{SYSTEM_NAME}} are integrated and tested, in which order, in which environment, and with which completion criteria.

### 1.2 Related Documents

| Document | ID / Link |
|---|---|
| Detailed design document | {{PROJECT}}-DD-001 |
| API specification | {{PROJECT}}-API-001 |
| Quality management plan | {{PROJECT}}-QMP-001 |
| Unit test report | {{PROJECT}}-UTR-001 |

## 2. Scope

> 📝 **Guidance:** List the components and interfaces in scope and explicitly what is out of scope. Interfaces with external systems belong to the external integration test.

| Type | Item | In scope |
|---|---|---|
| Component | Order service ↔ Inventory service | Yes |
| Component | Web UI ↔ BFF API | Yes |
| Batch | Nightly settlement job ↔ Order DB | Yes |
| External | Payment gateway (third party) | No (EIT) |

## 3. Integration Strategy

> 📝 **Guidance:** State the approach (top-down, bottom-up, sandwich) and the reason. Show the increments as a diagram and keep the order consistent with the build schedule.

- Approach: Sandwich — UI/BFF top-down, domain services bottom-up, meeting at the service layer.
- Reason: Domain services are reused by batch and UI; UI flows are high-risk for design changes.

```mermaid
flowchart LR
    subgraph INC1["Increment 1 (bottom-up)"]
        D1["Driver"] --> S1["Inventory service"] --> DB1[("Inventory DB")]
    end
    subgraph INC2["Increment 2 (bottom-up)"]
        D2["Driver"] --> S2["Order service"] --> S1b["Inventory service"]
    end
    subgraph INC3["Increment 3 (top-down)"]
        UI["Web UI"] --> BFF["BFF API"] --> ST["Order service stub"]
    end
    INC1 --> INC2 --> INC4["Increment 4: replace stub, full internal chain"]
    INC3 --> INC4
```

| Increment | Components | Stubs / drivers | Planned start | Planned end |
|---|---|---|---|---|
| 1 | Inventory service + DB | Driver for inventory API | YYYY-MM-DD | YYYY-MM-DD |
| 2 | Order + Inventory | Driver for order API | YYYY-MM-DD | YYYY-MM-DD |
| 3 | Web UI + BFF | Order service stub | YYYY-MM-DD | YYYY-MM-DD |
| 4 | Full internal chain | None | YYYY-MM-DD | YYYY-MM-DD |

### 3.1 Stubs, Drivers, and Contract Tests

| Name | Replaces | How built | Kept in sync by | Removed at |
|---|---|---|---|---|
| order-service-stub | Order service | Generated from OpenAPI spec | Consumer-driven contract test in CI | Increment 4 |

## 4. Test Approach

| Test type | Focus | Technique |
|---|---|---|
| Interface | Parameters, data types, codes, boundaries | Equivalence partitioning, boundary values |
| Data flow | Data created by A is read correctly by B | CRUD matrix |
| Transaction | Commit, rollback, compensation across components | State transition |
| Error propagation | Error codes, exceptions, retries between components | Error guessing, fault injection |
| Concurrency | Locking, duplicate requests | Parallel execution |
| Regression | Previous increments still work | Automated suite |

## 5. Test Environment

| Item | Value |
|---|---|
| Environment name | it-01 |
| Built by | IaC pipeline (same as staging) |
| Data store | PostgreSQL 16, schema version {{SCHEMA_VERSION}} |
| Deployed version | Tagged build per increment |
| Access | Test team VPN group |

## 6. Test Data Management

> 📝 **Guidance:** Define how data is created, isolated, reset, and protected. Never use unmasked production personal data.

| Data set | Purpose | Source | Reset method | Owner |
|---|---|---|---|---|
| DS-IT-01 | Standard orders | Seed script v1.2 | Truncate and reseed before each run | Tester A |
| DS-IT-02 | Boundary stock levels | Generated | Snapshot restore | Tester B |

## 7. Entry, Suspension, Resumption, and Exit Criteria

| Criterion | Definition |
|---|---|
| Entry | Unit test exit met for in-scope components; environment smoke test passed |
| Suspension | Blocking defect stops > 30% of cases, or environment unavailable > 4 hours |
| Resumption | Blocking defect fixed and smoke test passed |
| Exit | See quality gate in the phase guide; thresholds below |

| Exit metric | Target |
|---|---|
| Case execution | 100% |
| Pass rate | ≥ 98% |
| Open Critical / High defects | 0 |
| Interface coverage | 100% |

## 8. Defect Management

- Tool and workflow: per defect management guideline.
- Triage: daily at 10:00 with test lead, tech lead, and developers.
- Severity: Critical / High / Medium / Low as defined in the guideline.

## 9. Schedule and Resources

```mermaid
gantt
    title Integration test schedule
    dateFormat YYYY-MM-DD
    section Preparation
    Test design           :a1, 2026-01-05, 10d
    Environment and data  :a2, 2026-01-12, 5d
    section Execution
    Increment 1           :b1, after a2, 5d
    Increment 2           :b2, after b1, 5d
    Increment 3           :b3, after a2, 7d
    Increment 4           :b4, after b2, 7d
    section Closing
    Report and gate       :c1, after b4, 3d
```

| Role | Name | Allocation |
|---|---|---|
| Test lead | | 100% |
| Testers | | 2 × 100% |

## 10. Risks

| ID | Risk | Response |
|---|---|---|
| R-IT-01 | Order service delivered late | Keep stub alive; run increment 3 first |
| R-IT-02 | Environment instability | Reserve backup environment slot |

## 11. Deliverables

- Integration test specification
- Execution evidence (logs, screenshots, DB snapshots)
- Defect records
- Integration test report
