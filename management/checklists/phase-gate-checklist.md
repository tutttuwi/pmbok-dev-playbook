# Phase Gate Checklist

[English](phase-gate-checklist.md) | [日本語](phase-gate-checklist.ja.md)

Use this checklist to prepare for and run each phase gate (G0 to G6). Section 1 applies to **every** gate. Section 2 adds the key criteria of the **specific** gate. The PM completes the checklist, PMO / QA verifies it in the pre-check, and the result is attached to the [Phase gate review record](../templates/phase-gate-review-record.md).

- Priority: `Must` items that are `NG` normally lead to "Recycle" or "Conditional go" with an approved condition. `Should` items that are `NG` need a note explaining why.
- Result: `OK`, `NG`, or `N/A` (state the reason in Notes).
- The phase review checklists (e.g. [Requirements review checklist](../../phases/02-requirements/checklists/review-checklist.md)) remain the basis for deliverable quality; this checklist checks management readiness.

## 1. Generic Gate Criteria (All Gates)

### 1.1 Deliverables and Quality

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-01 | All planned deliverables of the exiting phase are complete and are at the version submitted for approval. | Must | | |
| PM-02 | Each deliverable has been reviewed with its phase review checklist, and review records (participants, findings by severity) exist. | Must | | |
| PM-03 | There are no open Critical/High review findings or defects, or each one has an approved disposition (fix date, workaround, or deferral). | Must | | |
| PM-04 | Every exit criterion in the phase guide has been assessed with evidence (link or document ID), not only marked "done". | Must | | |
| PM-05 | The project management plan, schedule, and budget have been updated for the next phase, and changes since the previous gate are explained. | Must | | |
| PM-06 | The requirements traceability matrix is updated to the deliverables of the exiting phase. | Should | | |
| PM-07 | Approved deliverables are under configuration management (tagged or baselined in the repository). | Should | | |

### 1.2 Scope, Schedule, and Finance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-08 | All open risks in the risk register have been reassessed, and new risks for the next phase have been identified. | Must | | |
| PM-09 | Every scope baseline change since the previous gate is covered by an approved change request; there is no unapproved scope. | Must | | |
| PM-10 | Schedule and cost performance are reported against the baseline, with a forecast to completion (SPI/CPI if EVM is used). | Must | | |
| PM-11 | Remaining contingency and management reserve are stated and are sufficient for the known risks of the remaining phases. | Should | | |
| PM-12 | The business case is still valid: benefits, costs, and key assumptions have been re-confirmed with the sponsor. | Must | | |

### 1.3 Risk, Issues, and Quality

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-13 | Every High risk (score >= 12) has an owner, a response strategy, and funded response actions. | Must | | |
| PM-14 | Open P1/P2 issues are listed with owners and due dates; none blocks the next phase without an agreed plan. | Must | | |
| PM-15 | Quality metrics of the phase are compared with the targets in the quality management plan, and outliers are explained. | Must | | |
| PM-16 | Conditions from the previous gate are closed, or carried forward with the approval of the decision makers. | Must | | |

### 1.4 Stakeholders, Resources, and Governance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-17 | The stakeholder register is up to date, and engagement gaps relevant to the next phase have actions. | Should | | |
| PM-18 | The RACI for the next phase is confirmed, and key roles (e.g. test lead, operations lead) are staffed. | Must | | |
| PM-19 | Entry criteria of the next phase (inputs, environments, tools, people) are met or have a dated plan. | Must | | |
| PM-20 | Tailoring decisions affecting the next phase are documented and approved. | Should | | |
| PM-21 | Contractual acceptance of vendor deliverables for the exiting phase is documented, where applicable. | Should | | |
| PM-22 | Legal, privacy, and security obligations relevant to the phase have been checked by the responsible function. | Must | | |
| PM-23 | Lessons learned from the exiting phase have been captured in the lessons learned register. | Should | | |
| PM-24 | The gate package was sent to the decision makers at least three working days before the gate meeting. | Should | | |
| PM-25 | Communication of the gate decision to the team and stakeholders is planned. | Should | | |

## 2. Gate-Specific Key Criteria

### 2.1 G0 Concept Approval (end of 01 Concept)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-30 | The business case quantifies benefits, costs, and options (including "do nothing") and has been reviewed by finance. | Must | | |
| PM-31 | The project charter names the sponsor and PM, defines objectives with measurable success criteria, and sets PM authority. | Must | | |
| PM-32 | A milestone schedule and an order-of-magnitude budget with stated accuracy range exist. | Must | | |

### 2.2 G1 Requirements Baseline (end of 02 Requirements)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-33 | Functional and non-functional requirements are signed off by the business owner and baselined. | Must | | |
| PM-34 | The WBS, schedule, and cost baselines are approved and consistent with the requirements baseline. | Must | | |
| PM-35 | The quality management plan and the defect management guideline are approved. | Must | | |

### 2.3 G2 Design Baseline (end of 04 Detailed Design)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-36 | Basic and detailed design documents are approved, and all requirements trace to design elements. | Must | | |
| PM-37 | Interface specifications are agreed in writing with every external system owner. | Must | | |
| PM-38 | Key architecture decisions are recorded as ADRs, and the threat model is reviewed by security. | Must | | |

### 2.4 G3 Build Complete (end of 06 Unit Test)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-39 | All modules are implemented, merged, and pass static analysis and code review gates. | Must | | |
| PM-40 | Unit test coverage and defect density meet the quality plan targets. | Must | | |
| PM-41 | Integration and external test environments, data, and partner test windows are confirmed. | Must | | |

### 2.5 G4 Test Complete (end of 11 System Integration Test)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-42 | Integration, external integration, and system test reports show that the exit and convergence criteria are met. | Must | | |
| PM-43 | Performance test results meet the non-functional targets, and open Critical/High vulnerabilities are zero. | Must | | |
| PM-44 | All Must requirements are verified by passed tests (RTM), and UAT readiness is confirmed by the business owner. | Must | | |

### 2.6 G5 Go-Live (within 12 Release, before cutover)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-45 | The release runbook has been rehearsed successfully, including rollback, within the planned cutover window. | Must | | |
| PM-46 | Operations has accepted the handover (monitoring, runbooks, on-call, service levels). | Must | | |
| PM-47 | The [go-live checklist](../../phases/12-release/checklists/go-live-checklist.md) of phase 12 is completed, and the business is ready (users trained, support desk briefed). | Must | | |

### 2.7 G6 Closure (after hypercare in 13 Operations)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PM-48 | Hypercare exit criteria are met (incident trend stable, no open Critical incidents). | Must | | |
| PM-49 | The project closure report is approved, and benefits ownership has been transferred. | Must | | |
| PM-50 | Contracts, accounts, temporary access, and environments are closed, and records are archived. | Must | | |

## 3. Review Record

| Item | Value |
|---|---|
| Gate | G0 / G1 / G2 / G3 / G4 / G5 / G6 |
| Pre-check date | YYYY-MM-DD |
| Gate meeting date | YYYY-MM-DD |
| Prepared by (PM) | |
| Verified by (PMO / QA) | |
| Scope | Generic criteria PM-01 to PM-25 and gate-specific criteria for this gate |
| Items NG (Must / Should) | {{N}} / {{N}} |
| Findings by severity (Critical / High / Medium / Low) | {{N}} / {{N}} / {{N}} / {{N}} |
| Decision | Go / Conditional go / Recycle / Hold / Stop |
| Link to gate record | {{PGR_ID}} |
