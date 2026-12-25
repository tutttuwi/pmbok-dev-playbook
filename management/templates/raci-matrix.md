# RACI Matrix

[English](raci-matrix.md) | [日本語](raci-matrix.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-RACI-001 |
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

> 📝 **Guidance:** The RACI matrix assigns responsibility for every key deliverable and decision. The default below covers the deliverables of all 13 phases; adjust roles and assignments to your organization and contract model (e.g. when a vendor builds the system, split "Developers" into vendor and in-house columns).

| Code | Meaning | Rule |
|---|---|---|
| R | Responsible: does the work | At least one per row |
| A | Accountable: approves and owns the outcome | Exactly one per row |
| C | Consulted: gives input before the work is done (two-way) | As needed |
| I | Informed: told about the result (one-way) | As needed |

Role abbreviations: **SP** Sponsor, **PM** Project Manager, **QA** PMO / QA, **BO** Business Owner / Users, **AR** Architect / Tech Lead, **DV** Developers, **TS** Testers, **OP** Operations, **SC** Security.

## 2. Role Assignment

| Role | Name(s) | Organization |
|---|---|---|
| SP | {{NAME}} | {{ORG}} |
| PM | {{NAME}} | {{ORG}} |
| QA | {{NAME}} | {{ORG}} |
| BO | {{NAME}} | {{ORG}} |
| AR | {{NAME}} | {{ORG}} |
| DV | {{NAME}} | {{ORG}} |
| TS | {{NAME}} | {{ORG}} |
| OP | {{NAME}} | {{ORG}} |
| SC | {{NAME}} | {{ORG}} |

## 3. Deliverables RACI (13 Phases)

| Phase | Deliverable | SP | PM | QA | BO | AR | DV | TS | OP | SC |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Concept proposal | A | R | I | R | C | | | | |
| 01 | Business case | A | R | C | R | C | | | I | |
| 01 | Project charter | A | R | I | C | I | | | | |
| 02 | Requirements definition | I | A | C | R | C | I | C | C | C |
| 02 | Non-functional requirements | I | A | C | C | R | I | C | C | C |
| 02 | Use case specification | | A | | R | C | I | C | | |
| 02 | Requirements traceability matrix | | A | C | C | R | I | R | | |
| 03 | Basic design document | | I | C | C | A | R | I | C | C |
| 03 | Architecture decision records | | I | | | A | R | | C | C |
| 03 | Screen specification | | I | | C | A | R | I | | |
| 03 | Interface specification | | I | | | A | R | C | C | C |
| 03 | Data model | | I | | C | A | R | | C | C |
| 03 | Network design | | I | I | I | A/R | I | I | C | C |
| 04 | Detailed design document | | I | C | | A | R | I | | |
| 04 | API specification | | I | | | A | R | C | | C |
| 04 | Physical database design | | I | | | A | R | | C | C |
| 04 | Batch job design | | I | | | A | R | | C | |
| 05 | Coding standards | | I | C | | A | R | | | C |
| 05 | Development workflow | | I | C | | A | R | | | C |
| 05 | Environment setup | | I | | | A | R | | C | C |
| 05 | Source code | | I | | | A | R | | | C |
| 06 | Unit test plan / specification / report | | I | C | | A | R | C | | |
| 07 | Integration test plan / specification / report | | A | C | | C | C | R | | |
| 08 | External integration test plan / interface test spec / report | | A | C | I | C | C | R | C | |
| 09 | Performance test plan / scenario / report | | A | C | I | C | C | R | C | |
| 10 | Threat model | | I | | | C | C | | | A/R |
| 10 | Security test plan / vulnerability assessment report | | I | C | I | C | C | R | | A |
| 11 | System test plan / scenario / report | | A | C | C | C | C | R | C | C |
| 12 | Release plan | I | A | C | C | C | C | C | R | C |
| 12 | Release runbook | | A | | | C | C | C | R | C |
| 12 | Release notes | | A | | C | C | R | C | I | |
| 12 | Operations handover | | A | C | C | C | C | | R | C |
| 13 | Operations design | | I | C | C | C | C | | A/R | C |
| 13 | Service level definition | C | I | | A | C | | | R | |
| 13 | Incident postmortem | | I | C | I | C | R | | A/R | C |
| 13 | Operations report | I | I | | I | | | | A/R | |

> 📝 **Guidance:** "A/R" means the same role is accountable and does the work. Where a deliverable has several authors, keep a single A.

## 4. Management Decisions RACI

| Decision / activity | SP | PM | QA | BO | AR | DV | TS | OP | SC |
|---|---|---|---|---|---|---|---|---|---|
| Phase gate decision (G0-G6) | A | R | C | C | C | I | I | I | I |
| Change request approval | A | R | C | C | C | I | I | I | I |
| Risk register maintenance | I | A/R | C | C | C | C | C | C | C |
| Go-live decision (G5) | A | R | C | C | C | I | C | C | C |
| Lessons learned | I | A | R | C | C | C | C | C | C |

## 5. Validation

- [ ] Every row has exactly one A.
- [ ] No role has more R assignments than its capacity allows (check against the schedule).
- [ ] Every person in section 2 has seen and accepted their assignments.
