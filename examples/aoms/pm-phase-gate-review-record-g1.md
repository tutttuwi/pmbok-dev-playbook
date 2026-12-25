# Phase Gate Review Record: AOMS G1 Requirements Baseline

[English](pm-phase-gate-review-record-g1.md) | [日本語](pm-phase-gate-review-record-g1.ja.md)

> Filled-in example for the fictional AOMS project. Template: [phase-gate-review-record.md](../../management/templates/phase-gate-review-record.md).

| Item | Value |
|---|---|
| Document ID | AOMS-PGR-G1 |
| Version | 1.0 |
| Status | Approved |
| Author | Takahashi (PM) |
| Reviewers | Suzuki (PMO), Kobayashi (QA lead) |
| Approver | Sato (Sponsor) |
| Last updated | 2027-03-26 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-03-19 | Takahashi | Gate package draft (sections 1–6) |
| 0.2 | 2027-03-23 | Takahashi | PMO pre-check comments reflected; package sent to decision makers |
| 1.0 | 2027-03-26 | Takahashi | Decision and conditions recorded after the gate meeting |

## 1. Gate Information

| Item | Value |
|---|---|
| Gate | G1 Requirements baseline |
| Phase(s) being exited | 02 Requirements Analysis and Definition |
| Next phase(s) | 03 Basic Design (then 04–07 in eight 2-week sprints) |
| Gate meeting date | 2027-03-26 |
| Decision makers | Sato (Sponsor), Ito (Business owner), Kato (Head of IT Division) |
| Presented by | Takahashi (PM) |
| PMO / QA pre-check date | 2027-03-22 |

## 2. Gate Process

```mermaid
flowchart LR
    A["Requirements reviews done<br/>(RR-01 to RR-06)"] --> B["PMO / QA pre-check<br/>(2027-03-22)"]
    B --> C["Gate package sent<br/>(2027-03-23)"]
    C --> D["G1 meeting<br/>(2027-03-26)"]
    D --> E{"Decision"}
    E -->|"Go"| F["03 Basic design starts<br/>scope baseline frozen"]
    E -->|"Conditional go (chosen)"| G["03 starts 2027-03-29<br/>2 conditions tracked"]
    E -->|"Recycle"| H["Rework and<br/>re-submit"]
    E -->|"Hold or stop"| I["Escalate to sponsor<br/>or close project"]
    H --> B
```

## 3. Exit Criteria Assessment

| # | Criterion | Source | Result (Met / Partially / Not met) | Evidence |
|---|---|---|---|---|
| 1 | All deliverables of the phase approved | Phase guide 02 | Partially | AOMS-REQ-001 and -002 approved; use case spec AOMS-REQ-003 has 2 open High findings on UC-03 |
| 2 | No open Critical/High review findings | Phase guide 02 | Partially | 2 High findings on UC-03 (carrier status mapping undefined); fix due 2027-04-09 |
| 3 | Requirements traceability complete | Phase guide 02 | Met | RTM AOMS-REQ-004 v1.0: 100% of Must FRs (FR-ORD-001 to FR-USR-001) traced to BEN / HLR and to planned test levels |
| 4 | NFRs measurable and agreed by Ops and Security | Phase guide 02 | Met | AOMS-REQ-002 v1.0 signed by Yamamoto and Nakamura; 99.5% availability trade-off accepted by sponsor |
| 5 | Plan, schedule, and budget updated for next phase | Phase gate checklist PM-05 | Met | PMP v1.1, schedule v1.1; bottom-up estimate for 03–12: JPY 156M vs baseline JPY 162M |
| 6 | Risks reassessed | Phase gate checklist PM-08 | Met | Risk register v1.1 reviewed 2027-03-26 (5 High risks) |
| 7 | Business case re-validated | Business case condition | Met | Business case v1.1: figures unchanged, NPV JPY 43M |

## 4. Deliverables Status

| Deliverable | Version | Review status | Approved by | Link |
|---|---|---|---|---|
| Requirements definition (AOMS-REQ-001) | 1.0 | Approved; 27 findings closed | Ito (Business owner) | [AOMS-REQ-001](02-requirements-definition.md) |
| Non-functional requirements (AOMS-REQ-002) | 1.0 | Approved; 12 findings closed | Ito, Yamamoto, Nakamura | [AOMS-REQ-002](02-non-functional-requirements.md) |
| Use case specification (AOMS-REQ-003) | 0.9 | Approved with 2 open High findings (UC-03) | Ito | AOMS-REQ-003 |
| Requirements traceability matrix (AOMS-REQ-004) | 1.0 | Approved | Kobayashi (QA lead) | AOMS-REQ-004 |
| Business case (AOMS-CON-002) | 1.1 | Re-validated | Sato | [AOMS-CON-002](01-business-case.md) |
| Risk register (AOMS-RSK-001) | 1.1 | Reviewed | Steering committee | [AOMS-RSK-001](pm-risk-register.md) (current version) |

## 5. Project Performance Summary

| Area | Status | Summary |
|---|---|---|
| Schedule | Green | G1 held on the baseline date; forecast G2 2027-06-18 and go-live 2028-01-09 unchanged |
| Cost | Green | Actual JPY 21.4M vs plan JPY 22.0M; EAC JPY 178M; contingency JPY 18M unused |
| Scope | Green | CR-001 approved (iPadOS Safari support, no cost); CR-002 deferred (customer CSV upload → phase 2) |
| Quality | Green | 48 review findings on AOMS-REQ-001 to -003 (0 Critical, 4 High) — 46 closed; review effort 6.2% of phase effort (target ≥ 5%) |
| Risk | Amber | 5 High risks; top 3: R-01 ERP spec delay, R-06 cross-company data exposure, R-03 customer adoption |
| Stakeholders | Amber | ERP team attended 1 of 3 interface workshops; IT Head to secure their participation |

### 5.1 Open items carried into the next phase

| ID | Type (risk / issue / finding / CR) | Description | Owner | Due |
|---|---|---|---|---|
| F-REQ-031, F-REQ-032 | Finding | UC-03: carrier status codes not mapped to customer-facing statuses | Ito | 2027-04-09 |
| I-03 | Issue | ERP team participation in interface design is low | Kato | 2027-04-02 |
| R-01 | Risk | ERP interface spec may miss 2027-04-30 | Watanabe | 2027-04-30 |
| CR-002 | CR | Customer CSV upload deferred to phase 2 (OI-003) | Ito | 2027-09-30 |

## 6. Plan for the Next Phase

- Key objectives and deliverables: Basic design from 2027-03-29 to 2027-06-18 — basic design document, screen specification, interface specification (IF-001 to IF-005), data model, network design, ADRs, test strategy; sprint 0 for CI and environments in June.
- Resource changes: Mirai Systems team grows from 4 to 9 people on 2027-04-12; ERP team assigns one interface engineer at 50%.
- Updated baselines requested for approval: scope baseline (AOMS-REQ-001 v1.0, AOMS-REQ-002 v1.0); schedule baseline v1.1 (gates G2–G6 unchanged); cost baseline JPY 162M plus JPY 18M contingency.

## 7. Decision

| Item | Value |
|---|---|
| Decision | Conditional go |
| Rationale | Requirements are complete and traced; the two open High findings affect only UC-03 and do not block basic design of the order flow. The ERP dependency is the main risk and needs a written commitment. |
| Re-review date (if recycle or hold) | - |

### 7.1 Conditions

| # | Condition | Owner | Due | Verified by | Status |
|---|---|---|---|---|---|
| 1 | Close the 2 High findings on UC-03 and re-approve AOMS-REQ-003 as v1.0 | Ito | 2027-04-09 | Suzuki (PMO) | Closed 2027-04-08 |
| 2 | Obtain written commitment from the ERP team for the interface spec date (2027-04-30) | Kato | 2027-04-02 | Takahashi | Closed 2027-04-01 (commitment received; later missed, see R-01) |

### 7.2 Approval

| Role | Name | Decision | Date | Signature / approval record |
|---|---|---|---|---|
| Sponsor | Sato | Conditional go | 2027-03-26 | Minutes SC-2027-03 |
| Business Owner | Ito | Conditional go | 2027-03-26 | Minutes SC-2027-03 |
| IT Head | Kato | Conditional go | 2027-03-26 | Minutes SC-2027-03 |
| Project Manager | Takahashi | (presenter) | 2027-03-26 | - |
| PMO / QA | Suzuki | (advisory) Recommended conditional go | 2027-03-22 | Pre-check memo PMO-G1 |
