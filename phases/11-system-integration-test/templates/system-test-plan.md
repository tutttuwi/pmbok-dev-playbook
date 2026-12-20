# System Test Plan

[English](system-test-plan.md) | [日本語](system-test-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SIT-001 |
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

### 1.1 Objectives

> 📝 **Guidance:** State what this test level must prove and for which release, e.g. "Demonstrate that {{SYSTEM_NAME}} release {{RELEASE}} supports all in-scope business scenarios end to end with migrated data in a production-equivalent environment, and meets the non-functional requirements for availability, recoverability, and batch processing."

### 1.2 Test basis

| Document | ID / version |
|---|---|
| Requirements definition | {{PROJECT}}-REQ-001 v{{VERSION}} |
| Non-functional requirements | {{PROJECT}}-REQ-002 v{{VERSION}} |
| Requirements traceability matrix | {{PROJECT}}-REQ-004 v{{VERSION}} |
| Data migration plan | {{PROJECT}}-MIG-001 v{{VERSION}} |
| Operations design (draft) | {{PROJECT}}-OPS-001 v{{VERSION}} |

## 2. Scope

### 2.1 In scope

| ID | Business area / non-functional item | Scenarios (planned) | Priority |
|---|---|---|---|
| SA-01 | Order to cash | 45 | High |
| SA-02 | Procure to pay | 30 | High |
| SA-03 | Month-end and year-end closing | 20 | High |
| NF-01 | Availability and failover | 8 | High |
| NF-02 | Backup and restore | 6 | High |
| NF-03 | Batch window | 5 | High |
| NF-04 | Operations procedures | 15 | Medium |
| MG-01 | Data migration verification | 12 | High |

### 2.2 Out of scope

| Item | Reason / where covered |
|---|---|
| Peak load and stress | Performance test (phase 09) |
| Vulnerability testing | Security test (phase 10) |
| Usability evaluation by end users | UAT |

## 3. Test Approach

> 📝 **Guidance:** Explain how scenarios are derived (from use cases, business flows, and calendar events), how business users take part, and how regression is handled when new builds are deployed.

- Scenarios are derived from the business flow diagrams and use cases and reviewed by business users.
- Each scenario chains multiple functions and external systems and verifies data at each hand-off point.
- Calendar-driven processing is tested with system date shifting in a controlled sequence (see section 6).
- Non-functional and operational tests are executed by Ops using the draft runbooks; the runbooks are corrected as part of the test.
- Each new build is deployed only at agreed times and followed by a smoke test and a risk-based regression set.

### 3.1 Test cycles

```mermaid
flowchart LR
    C0["Cycle 0: environment and smoke test"] --> C1["Cycle 1: core business flows"]
    C1 --> C2["Cycle 2: full scope incl. calendar and non-functional"]
    C2 --> C3["Cycle 3: regression with final migration rehearsal data"]
    C3 --> R["UAT readiness review"]
```

## 4. Test Environment

> 📝 **Guidance:** List every difference from production and its impact on the validity of results. Differences in redundancy, data volume, or external connections must be explicitly accepted.

| Item | Production | SIT environment | Difference impact |
|---|---|---|---|
| Application servers | 4 nodes, 2 zones | 2 nodes, 2 zones | Failover behavior equivalent; capacity lower |
| Database | Primary + standby, 2 zones | Primary + standby, 2 zones | None |
| External system A | Production | Partner's test environment | Partner data differs |
| External system B | Production | Stub (approved) | Error patterns limited to stub scenarios |
| Data volume | 10 million orders | 10 million orders (migrated) | None |

## 5. Test Data

| Data set | Source | Masking | Owner |
|---|---|---|---|
| Master and transaction data | Migration rehearsal 2 | Personal data masked | Migration lead |
| Edge-case data | Created by testers | Synthetic | Test lead |
| External system data | Partner test environment | Partner-managed | Partner manager |

## 6. Calendar Plan

> 📝 **Guidance:** Plan the sequence of system dates so that daily, monthly, and yearly processing is covered without resetting the environment repeatedly.

| Step | System date | Processing confirmed |
|---|---|---|
| 1 | YYYY-03-28 | Normal daily operations |
| 2 | YYYY-03-31 | Month-end and fiscal year-end batches |
| 3 | YYYY-04-01 | New fiscal year start, master switch-over |
| 4 | YYYY-04-30 | First month-end of the new year |

## 7. Schedule

```mermaid
gantt
    title System integration test schedule
    dateFormat YYYY-MM-DD
    section Preparation
    Environment build and smoke test :p1, 2026-03-02, 5d
    Migration data load              :p2, after p1, 2d
    section Execution
    Cycle 1 core flows               :e1, after p2, 10d
    Cycle 2 full scope               :e2, after e1, 15d
    Cycle 3 regression               :e3, after e2, 5d
    section Closure
    Report and UAT readiness review  :r1, after e3, 2d
```

## 8. Entry, Suspension, Resumption, and Exit Criteria

| Type | Criteria |
|---|---|
| Entry | Integration and external integration test exit met; environment and migrated data verified; scenarios approved |
| Suspension | Blocked rate > 20% for 2 consecutive days; environment unavailable > 4 hours; data corruption |
| Resumption | Root cause fixed and smoke test passed |
| Exit | 100% executed; pass rate ≥ 98%; 0 open Critical; 0 open High without approved workaround; Medium ≤ {{N}}; non-functional targets met |

## 9. Defect Management

- Defects follow the [defect management guideline](../../../management/templates/defect-management-guideline.md).
- Severity: Critical (business stops, data corruption), High (major function unusable, no workaround), Medium (workaround exists), Low (cosmetic).
- Defect triage meeting: daily at {{TIME}} with test lead, tech lead, and business representative.

## 10. Progress Reporting

| Report | Frequency | Content | Audience |
|---|---|---|---|
| Daily progress | Daily | Planned vs executed vs passed, blocked, new defects | Project team |
| Weekly status | Weekly | Trend charts, risks, forecast to exit | PM, business owner |
| Exit report | Once | System test report | Steering committee |

## 11. Roles

| Role | Name | Responsibility |
|---|---|---|
| Test lead | | Plan, coordinate, report |
| Business representative | | Scenario review, result confirmation |
| Ops lead | | Environment, operational tests, runbooks |
| Migration lead | | Migration data load and reconciliation |
| Tech lead | | Defect triage and fix coordination |

## 12. Risks

| Risk | Response |
|---|---|
| External system test environment not available as scheduled | Agree availability windows in advance; prepare approved stubs as fallback |
| Migration rehearsal delayed | Start Cycle 1 with previous rehearsal data; re-run key scenarios on new data |
