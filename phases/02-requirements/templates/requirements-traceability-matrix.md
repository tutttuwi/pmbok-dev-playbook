# Requirements Traceability Matrix: {{SYSTEM_NAME}}

[English](requirements-traceability-matrix.md) | [日本語](requirements-traceability-matrix.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REQ-004 |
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

## 1. Purpose

> 📝 **Guidance:** The traceability matrix (RTM) proves that every requirement is justified by a business objective (backward traceability) and is designed, implemented, and tested (forward traceability). Create it in requirements definition and keep it updated in every later phase. For large projects, maintain it as a CSV or in a requirements tool and export to Markdown for reviews.

## 2. Traceability Model

```mermaid
flowchart LR
    OBJ["Business objective (OBJ)"] --> REQ["Requirement (FR / NFR)"]
    REQ --> UC["Use case (UC)"]
    REQ --> BD["Basic design (BD)"]
    BD --> DD["Detailed design (DD)"]
    DD --> SRC["Source module"]
    SRC --> UT["Unit test (UT)"]
    DD --> IT["Integration test (IT)"]
    BD --> EIT["External integration test (EIT)"]
    REQ --> SIT["System integration test (SIT)"]
    REQ --> UAT["User acceptance (AC)"]
```

| Phase | ID prefix | Filled in by |
|---|---|---|
| Concept | OBJ, HLR | PM |
| Requirements | FR, NFR, UC, AC | Business analyst / Architect |
| Basic design | BD-section, SCR, IF, ENT | Architect |
| Detailed design | DD-module, API | Developers |
| Test phases | UT, IT, EIT, PT, SEC, SIT case IDs | Testers |

## 3. Matrix: Functional Requirements

> 📝 **Guidance:** One row per requirement. Leave cells empty until the phase is reached, but never leave a row without an objective. Status values: Proposed / Approved / Designed / Implemented / Verified / Deferred / Deleted.

| Req ID | Summary | Priority | Objective | Use case | Basic design | Detailed design | Test cases | Status |
|---|---|---|---|---|---|---|---|---|
| FR-001 | Register order with up to 100 lines | Must | OBJ-01 | UC-01 | SCR-010, ENT-ORDER | | SIT-ORD-001 | Approved |
| FR-002 | Check stock via ERP before confirmation | Must | OBJ-01 | UC-01, UC-04 | IF-002 | | EIT-IF002-001, SIT-ORD-002 | Approved |
| FR-003 | Route over-limit orders to approval | Must | OBJ-02 | UC-03 | SCR-030 | | SIT-APR-001 | Approved |

## 4. Matrix: Non-Functional Requirements

| Req ID | Summary | Objective | Design element | Verification phase | Test cases | Status |
|---|---|---|---|---|---|---|
| NFR-PE-01 | Online response p95 ≤ 2 s | OBJ-01 | Architecture: cache, autoscaling (ADR-003) | Performance test | PT-SCN-01 | Approved |
| NFR-SE-05 | Customers see only own data | OBJ-03 | Authorization design | Security test | SEC-AC-004 | Approved |
| NFR-RE-04 | RTO 1 hour | OBJ-03 | Multi-zone deployment | System integration test | SIT-DR-001 | Approved |

## 5. Coverage Summary

> 📝 **Guidance:** Update at each phase gate. Any gap must be explained or turned into an action item.

| Check | Count | Target | Result |
|---|---|---|---|
| Requirements without objective (orphans) | | 0 | |
| Must requirements without acceptance criteria | | 0 | |
| Approved requirements without design reference (after basic design) | | 0 | |
| Approved requirements without test case (after test design) | | 0 | |
| Test cases without requirement reference | | 0 (or justified) | |

## 6. Change History of Requirements

| Date | Req ID | Change | Change request | Impact |
|---|---|---|---|---|
| YYYY-MM-DD | FR-001 | Max lines 50 → 100 | CR-005 | SCR-010, SIT-ORD-001 updated |

## 7. Maintenance Rules

- The RTM owner is the {{ROLE}}; updates are made within 2 business days of a change.
- Requirement IDs are never reused; deleted requirements keep their row with status "Deleted".
- Changes after baseline require an approved [change request](../../../management/templates/change-request.md).
