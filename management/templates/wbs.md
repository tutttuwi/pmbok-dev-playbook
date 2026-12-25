# Work Breakdown Structure (WBS)

[English](wbs.md) | [日本語](wbs.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-WBS-001 |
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

## 1. Purpose and Rules

> 📝 **Guidance:** The WBS decomposes the total scope into deliverable-oriented work packages. Together with the requirements definition and the WBS dictionary it forms the scope baseline. Work not in the WBS is out of scope.

Decomposition rules for this project:

- Level 1 is the project, level 2 is the lifecycle phase (aligned to the 13 phases of this playbook) plus project management, level 3 is the deliverable, level 4 (optional) is the work package.
- The 100% rule applies: the children of each element add up to exactly the parent's scope.
- A work package is 8 to 80 hours of effort and has a single owner.
- WBS IDs never change once baselined; removed elements are marked "Cancelled".

## 2. WBS Diagram

> 📝 **Guidance:** Keep the diagram at levels 1-3. Put level 4 detail in the dictionary or the task tool.

```mermaid
mindmap
  root((Project))
    0 Project Management
      0.1 Planning
      0.2 Monitoring and Control
      0.3 Phase Gates
      0.4 Closure
    1 Concept
      1.1 Concept Proposal
      1.2 Business Case
      1.3 Project Charter
    2 Requirements
      2.1 Requirements Definition
      2.2 Non-functional Requirements
      2.3 Traceability Matrix
    3 Basic Design
      3.1 Architecture and ADRs
      3.2 Screen and Interface Specs
      3.3 Logical Data Model
      3.4 Network Design
    4 Detailed Design
      4.1 Module Design
      4.2 API Specification
      4.3 Physical DB Design
    5 Implementation
      5.1 Environment Setup
      5.2 Source Code
    6 Unit Test
      6.1 Unit Test Spec and Report
    7 Integration Test
      7.1 Integration Test Spec and Report
    8 External Integration Test
      8.1 Interface Test Spec and Report
    9 Performance Test
      9.1 Performance Test Report
    10 Security Test
      10.1 Threat Model
      10.2 Vulnerability Report
    11 System Integration Test
      11.1 System Test Report
    12 Release
      12.1 Release Plan and Runbook
      12.2 Operations Handover
    13 Operations
      13.1 Operations Design
      13.2 Service Levels
```

## 3. WBS Dictionary

> 📝 **Guidance:** One row per level-3 element (or work package). Acceptance criteria must be verifiable; refer to the review checklist of the phase where possible. Effort is the baseline estimate in person-days.

| WBS ID | Element | Description | Deliverable / template | Owner | Effort (pd) | Acceptance criteria |
|---|---|---|---|---|---|---|
| 0.1 | Planning | Prepare and baseline management plans | [Project management plan](project-management-plan.md) | PM | 15 | Approved at G1 |
| 0.2 | Monitoring and Control | Weekly status, risk, issue, change control | [Status report](status-report.md) | PM | 2/week | Reports issued on time |
| 0.3 | Phase Gates | Prepare and run gates G0-G6 | [Phase gate review record](phase-gate-review-record.md) | PM | 3/gate | Gate record signed |
| 0.4 | Closure | Lessons learned and closure | [Project closure report](project-closure-report.md) | PM | 5 | Approved at G6 |
| 1.2 | Business Case | Benefits, costs, options analysis | Business case | Business Owner | 10 | Approved at G0 |
| 1.3 | Project Charter | Objectives, high-level scope, authority | Project charter | Sponsor | 3 | Signed by sponsor |
| 2.1 | Requirements Definition | Functional requirements and business rules | Requirements definition | Business Owner | 40 | REQ checklist passed, G1 approved |
| 2.2 | Non-functional Requirements | Performance, availability, security, operations | Non-functional requirements | Architect | 15 | Measurable targets for each item |
| 3.1 | Architecture and ADRs | System architecture and key decisions | Basic design document, ADRs | Architect | 20 | BD checklist passed |
| 4.2 | API Specification | Internal and external API details | API specification | Tech Lead | 15 | DD checklist passed |
| 5.2 | Source Code | Implementation of all modules | Source repository | Developers | 300 | Static analysis clean, reviewed |
| 6.1 | Unit Test | Unit test design, execution, report | Unit test report | Developers | 80 | Coverage target met |
| 7.1 | Integration Test | Component integration test | Integration test report | Testers | 40 | Exit criteria met |
| 8.1 | External Integration Test | Tests with external systems | External integration test report | Testers | 30 | All interfaces verified |
| 9.1 | Performance Test | Load, stress, endurance tests | Performance test report | Testers | 25 | NFR targets met |
| 10.2 | Security Test | Vulnerability assessment and fixes | Vulnerability assessment report | Security | 20 | No open Critical/High |
| 11.1 | System Integration Test | End-to-end business scenarios | System test report | Testers | 50 | UAT readiness confirmed |
| 12.1 | Release Plan and Runbook | Cutover planning and rehearsal | Release plan, runbook | Ops | 15 | Rehearsal successful, G5 approved |
| 12.2 | Operations Handover | Knowledge transfer to operations | Operations handover | Ops | 10 | Ops sign-off |
| 13.2 | Service Levels | SLO / SLA definition and monitoring | Service level definition | Ops | 5 | Agreed with business |

## 4. Scope Exclusions

> 📝 **Guidance:** List items stakeholders might assume are included but are not. This prevents disputes later.

| # | Excluded item | Reason / where handled |
|---|---|---|
| 1 | Data cleansing of legacy master data | Business department responsibility |
| 2 | End-user training delivery | Separate training project |

## 5. Summary by Phase

| Level 2 | Effort (pd) | Share |
|---|---|---|
| 0 Project Management | {{EFFORT}} | {{PERCENT}} |
| 1-4 Concept to Detailed Design | {{EFFORT}} | {{PERCENT}} |
| 5-6 Implementation and Unit Test | {{EFFORT}} | {{PERCENT}} |
| 7-11 Test phases | {{EFFORT}} | {{PERCENT}} |
| 12-13 Release and Operations | {{EFFORT}} | {{PERCENT}} |
| **Total** | {{EFFORT}} | 100% |
