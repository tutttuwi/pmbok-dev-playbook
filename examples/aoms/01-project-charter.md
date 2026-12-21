# Project Charter: AOMS — Aozora Online Order Management System

[English](01-project-charter.md) | [日本語](01-project-charter.ja.md)

> Filled-in example for the fictional AOMS project. Template: [project-charter.md](../../phases/01-concept/templates/project-charter.md).

| Item | Value |
|---|---|
| Document ID | AOMS-CON-003 |
| Version | 1.1 |
| Status | Approved |
| Author | Takahashi (PM) |
| Reviewers | Ito (Business owner), Watanabe (Architect), PMO |
| Approver | Sato (Sponsor, Executive Officer, Sales Division) |
| Last updated | 2027-07-12 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-01-15 | Takahashi | Initial draft |
| 0.9 | 2027-01-22 | Takahashi | Reflected steering committee comments (governance table, reserves) |
| 1.0 | 2027-01-29 | Takahashi | Approved at gate G0 |
| 1.1 | 2027-07-12 | Takahashi | CR-003 approved: added objective BEN-03 (cut-off 15:00 → 17:00) and HLR-05; contingency reserve reduced by JPY 6M |

## 1. Project Overview

| Item | Value |
|---|---|
| Project name | AOMS — Aozora Online Order Management System |
| Project ID | AOMS |
| Sponsor | Sato, Executive Officer, Sales Division |
| Project manager | Takahashi |
| Related documents | [Business case](01-business-case.md) (AOMS-CON-002), concept proposal (AOMS-CON-001) |

## 2. Purpose and Justification

Aozora Trading Co., Ltd. (fictional) is a wholesale distributor of food-service supplies. About 800 customer companies (restaurants, hotels) order by fax, e-mail, and phone. Forty sales-admin staff re-key about 1,200 orders per day into the ERP. Manual entry takes 240 hours per month and 3% of orders contain entry errors, which cause wrong deliveries, returns of perishable goods, and credit notes.

AOMS gives customers a self-service web channel and passes orders to the ERP without re-keying. The project is part of the mid-term plan "digitalize customer touchpoints". The [business case](01-business-case.md) shows an NPV of about JPY 95 million over 5 years.

## 3. Measurable Objectives and Success Criteria

| ID | Objective | Success criterion | Measured by | When |
|---|---|---|---|---|
| BEN-01 | Reduce manual order entry | 240 h/month → 40 h/month | Time tracking of sales-admin team | Go-live + 3 months |
| BEN-02 | Reduce order errors | Error rate 3% → 0.5% | Credit notes and re-delivery records in ERP | Go-live + 6 months |
| BEN-03 | Later order cut-off (added by CR-003) | Cut-off 15:00 → 17:00 for next-day delivery | System setting and delivery records | Go-live |
| OBJ-04 | Customer adoption | 60% of orders placed online | AOMS order log vs. ERP order count | Go-live + 6 months |
| PS-01 | Deliver within budget | Actual cost ≤ JPY 180M incl. contingency | Monthly cost report | Project closure |
| PS-02 | Deliver on time | Go-live on 2028-01-09 (first business day 2028-01-11) | Schedule baseline | Go-live |
| PS-03 | Release quality | 0 open Critical / High defects at G5 | Defect log | G5 |

## 4. High-Level Scope

| In scope | Out of scope |
|---|---|
| Customer web ordering (PC and tablet browsers) | Native mobile apps |
| Order change / cancel before cut-off | Online payment (invoicing stays in ERP) |
| Stock availability and shipment tracking | Changes to ERP business logic (ERP team owns its interface endpoints only) |
| Sales-admin review screens, user and company administration | EDI with national restaurant chains (candidate for phase 2) |
| Integration with ERP (IF-001, IF-002, IF-004) and carrier shipping API (IF-003) | Supplier-side procurement |
| Migration of customer master and user accounts, training, hypercare | Decommissioning of fax servers (separate IT task after go-live + 6 months) |

### 4.1 High-Level Requirements

| ID | Requirement |
|---|---|
| HLR-01 | Customers can place, change, and cancel orders online from 06:00 to 22:00 JST every day |
| HLR-02 | Confirmed orders are passed to the ERP without manual re-keying |
| HLR-03 | Customers can see stock availability before ordering and track shipments after ordering |
| HLR-04 | Sales-admin staff can review and correct exception orders |
| HLR-05 | Orders received by 17:00 are delivered the next day (added by CR-003) |

## 5. Milestones

```mermaid
gantt
    title AOMS milestone overview
    dateFormat YYYY-MM-DD
    section Gates
    G0 Charter approved           :milestone, g0, 2027-01-29, 0d
    G1 Requirements baseline      :milestone, g1, 2027-03-26, 0d
    G2 Design baseline            :milestone, g2, 2027-06-18, 0d
    G3 Build complete             :milestone, g3, 2027-09-24, 0d
    G4 Test complete              :milestone, g4, 2027-12-17, 0d
    G5 Go or No-Go                :milestone, g5, 2028-01-07, 0d
    G6 Project closure            :milestone, g6, 2028-02-25, 0d
    section Release
    Cutover weekend               :milestone, gl, 2028-01-09, 0d
    Hypercare                     :hc, 2028-01-11, 2028-02-10
```

| Milestone | Target date | Gate owner |
|---|---|---|
| Kickoff | 2027-01-11 | PM |
| G0 Charter approved | 2027-01-29 | Sponsor |
| G1 Requirements baseline | 2027-03-26 | Steering committee |
| G2 Design baseline | 2027-06-18 | Steering committee |
| G3 Build complete | 2027-09-24 | Steering committee |
| G4 Test complete | 2027-12-17 | Steering committee |
| G5 Go / No-Go | 2028-01-07 | Sponsor |
| Cutover / first business day | 2028-01-09 / 2028-01-11 | Sponsor |
| Hypercare end | 2028-02-10 | Ops lead |
| G6 Project closure | 2028-02-25 | Sponsor |

## 6. Budget

| Item | Amount |
|---|---|
| Approved budget (excl. contingency) | JPY 162 million |
| Contingency reserve (PM-controlled) | JPY 18 million (10% of total); JPY 12 million remaining after CR-003 |
| Management reserve (sponsor-controlled) | JPY 9 million, held by the Sales Division outside the project budget |

## 7. Assumptions and Constraints

| Type | Description |
|---|---|
| Assumption | Sales-admin subject-matter experts (3 people) are available 50% during requirements and user acceptance |
| Assumption | The ERP team delivers the order and stock interface specifications by 2027-04-30 |
| Assumption | The carrier (external company) provides a test environment for IF-003 from 2027-09 |
| Constraint | Go-live must avoid the December year-end peak; cutover only on a weekend with ERP downtime agreed |
| Constraint | Must run on the company-approved cloud platform in Japan regions |
| Constraint | Order data is retained for 7 years |

## 8. High-Level Risks

| ID | Risk | Owner |
|---|---|---|
| R-01 | ERP interface specification is delayed and blocks integration design | Watanabe |
| R-02 | Morning peak (08:00–10:00) response time targets are not met | Watanabe |
| R-03 | Customers keep ordering by fax and online share stays below 60% | Ito |
| R-04 | Carrier API test environment is limited or unstable | Takahashi |
| R-05 | Sales-admin SMEs are not available enough during requirements and acceptance | Ito |

## 9. Key Stakeholders

| Name / group | Role | Interest / expectation |
|---|---|---|
| Sato | Sponsor | Benefit realization, budget, customer satisfaction |
| Ito and the sales-admin team (40 staff) | Business owner / primary users | Less re-keying, fewer errors, workable exception handling |
| Customer companies (~800) | External users | Easy ordering, accurate stock and delivery information |
| IT Division (ERP team) | Interface provider | Stable ERP load, clear interface contract |
| Yamamoto and IT Operations | Operator | Stable, monitorable system; clear runbooks |
| Nakamura and Security | Security lead | Protection of customer data; OWASP ASVS Level 2 |
| Mirai Systems (fictional SI partner) | Development partner | Clear scope and acceptance criteria |

## 10. Governance and PM Authority

| Decision | PM | Steering committee | Sponsor |
|---|---|---|---|
| Staffing within approved budget | Decides | Informed | - |
| Use of contingency reserve | Decides up to JPY 3M per item | Approves above | - |
| Scope change affecting milestones | Proposes | Approves | Informed |
| Use of management reserve / budget increase | Proposes | Recommends | Approves |

```mermaid
flowchart TD
    Sponsor["Sponsor (Sato)"] --> SC["Steering committee (monthly)"]
    SC --> PM["Project manager (Takahashi)"]
    PMO["PMO / QA"] -.->|"assurance"| SC
    PM --> Biz["Business owner (Ito)"]
    PM --> Tech["Architect / Tech lead (Watanabe)"]
    PM --> Test["QA lead (Kobayashi)"]
    PM --> Ops["Ops lead (Yamamoto)"]
    PM --> Sec["Security lead (Nakamura)"]
    Tech --> SI["Mirai Systems team"]
```

## 11. Exit Criteria (Project Closure)

- All deliverables accepted by the business owner (Ito).
- Operations handover completed and accepted by IT Operations (Yamamoto) at the end of hypercare (2028-02-10).
- Project closure report and lessons learned approved at G6 (2028-02-25).

## 12. Approval

| Role | Name | Signature / approval record | Date |
|---|---|---|---|
| Sponsor | Sato | Approved at G0 (minutes SC-2027-01); v1.1 approved with CR-003 | 2027-01-29 / 2027-07-12 |
| Project manager | Takahashi | Accepted | 2027-01-29 / 2027-07-12 |
