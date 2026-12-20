# Phase Gate Review Record

[English](phase-gate-review-record.md) | [日本語](phase-gate-review-record.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-PGR-G{{N}} |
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

## 1. Gate Information

> 📝 **Guidance:** Prepare one record per gate. Send the gate package (this record with sections 1-6 completed, plus the referenced deliverables) to decision makers at least three working days before the meeting. Use the [Phase gate checklist](../checklists/phase-gate-checklist.md) to prepare.

| Item | Value |
|---|---|
| Gate | G0 Concept approval / G1 Requirements baseline / G2 Design baseline / G3 Build complete / G4 Test complete / G5 Go-live / G6 Closure |
| Phase(s) being exited | e.g. 02 Requirements Analysis and Definition |
| Next phase(s) | e.g. 03 Basic Design |
| Gate meeting date | YYYY-MM-DD |
| Decision makers | {{SPONSOR}}, steering committee members |
| Presented by | {{PM_NAME}} |
| PMO / QA pre-check date | YYYY-MM-DD |

## 2. Gate Process

```mermaid
flowchart LR
    A["Deliverables reviewed<br/>(phase checklists)"] --> B["PMO / QA pre-check<br/>(phase gate checklist)"]
    B --> C["Gate package sent<br/>(3 days before)"]
    C --> D["Gate meeting"]
    D --> E{"Decision"}
    E -->|"Go"| F["Next phase starts<br/>baselines frozen"]
    E -->|"Conditional go"| G["Next phase starts<br/>conditions tracked"]
    E -->|"Recycle"| H["Rework and<br/>re-submit"]
    E -->|"Hold or stop"| I["Escalate to sponsor<br/>or close project"]
    H --> B
```

## 3. Exit Criteria Assessment

> 📝 **Guidance:** List the exit criteria from the phase guide (section "Reviews and Quality Gate") and the generic criteria from the phase gate checklist. Give evidence for each, not just "OK".

| # | Criterion | Source | Result (Met / Partially / Not met) | Evidence |
|---|---|---|---|---|
| 1 | All deliverables of the phase approved | Phase guide | Met | Review records RR-021 to RR-028 |
| 2 | No open Critical/High review findings | Phase guide | Partially | 2 High findings in interface spec, fix due YYYY-MM-DD |
| 3 | Requirements traceability complete | Phase guide | Met | RTM v1.0, 100% of Must requirements traced |
| 4 | Plan, schedule, and budget updated for next phase | Phase gate checklist PM-05 | Met | PMP v1.2, schedule v1.1 |
| 5 | Risks reassessed | Phase gate checklist PM-08 | Met | Risk register reviewed YYYY-MM-DD |

## 4. Deliverables Status

| Deliverable | Version | Review status | Approved by | Link |
|---|---|---|---|---|
| Requirements definition | 1.0 | Approved | BO | {{LINK}} |
| Non-functional requirements | 1.0 | Approved with 2 open findings | Architect | {{LINK}} |

## 5. Project Performance Summary

| Area | Status | Summary |
|---|---|---|
| Schedule | Green / Amber / Red | Baseline vs forecast for next gate and go-live |
| Cost | Green / Amber / Red | Actual vs budget, EAC, reserve remaining |
| Scope | Green / Amber / Red | CRs approved / pending in this phase |
| Quality | Green / Amber / Red | Review/test metrics vs targets in the quality plan |
| Risk | Green / Amber / Red | Number of High risks, top 3 risks |
| Stakeholders | Green / Amber / Red | Engagement gaps |

### 5.1 Open items carried into the next phase

| ID | Type (risk / issue / finding / CR) | Description | Owner | Due |
|---|---|---|---|---|
| I-014 | Issue | Partner test window not confirmed | PM | YYYY-MM-DD |

## 6. Plan for the Next Phase

- Key objectives and deliverables: {{SUMMARY}}
- Resource changes: {{CHANGES}}
- Updated baselines requested for approval: {{BASELINES}}

## 7. Decision

| Item | Value |
|---|---|
| Decision | Go / Conditional go / Recycle / Hold / Stop |
| Rationale | {{RATIONALE}} |
| Re-review date (if recycle or hold) | YYYY-MM-DD |

### 7.1 Conditions

| # | Condition | Owner | Due | Verified by | Status |
|---|---|---|---|---|---|
| 1 | Close 2 High findings in interface spec | Architect | YYYY-MM-DD | PMO / QA | Open |

### 7.2 Approval

| Role | Name | Decision | Date | Signature / approval record |
|---|---|---|---|---|
| Sponsor | | | | |
| Business Owner | | | | |
| IT Head | | | | |
| Project Manager | | (presenter) | | |
| PMO / QA | | (advisory) | | |
