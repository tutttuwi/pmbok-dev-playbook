# Project Closure Report

[English](project-closure-report.md) | [日本語](project-closure-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-PCR-001 |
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

## 1. Executive Summary

> 📝 **Guidance:** Prepare this report after hypercare in phase 13, for gate G6. In half a page, state whether the project delivered what the charter promised, at what cost and time, and what remains open. Be honest about shortfalls; this report is used for future funding decisions and benchmarking.

| Item | Value |
|---|---|
| Project name | {{PROJECT_NAME}} |
| Sponsor | {{SPONSOR}} |
| Project manager | {{PM_NAME}} |
| Planned period (baseline) | YYYY-MM-DD to YYYY-MM-DD |
| Actual period | YYYY-MM-DD to YYYY-MM-DD |
| Go-live date | YYYY-MM-DD |
| Overall assessment | Successful / Partially successful / Unsuccessful |

{{SUMMARY}}

## 2. Achievement of Objectives

> 📝 **Guidance:** Compare against the objectives in the project charter and the business case. Some benefits materialize only after closure: name who will measure them and when.

| Objective (from charter) | Success criterion | Result at closure | Achieved | Benefit owner after closure |
|---|---|---|---|---|
| Halve order lead time | Average lead time <= 2 days | 2.4 days after 1 month | Partially (trend positive) | Sales Operations Manager |
| Retire legacy order system | Legacy system shut down | Shut down YYYY-MM-DD | Yes | IT Head |

## 3. Performance Against Baselines

### 3.1 Scope

| Item | Baseline | Final | Notes |
|---|---|---|---|
| Functional requirements | 145 | 151 | +8 via CRs, -2 deferred to release 2 |
| Approved change requests | — | 12 | List in change log |
| Deferred items | — | 2 | Handed to product backlog |

### 3.2 Schedule

| Milestone | Baseline | Actual | Variance |
|---|---|---|---|
| G1 Requirements baseline | YYYY-MM-DD | YYYY-MM-DD | +15 d |
| G4 Test complete | YYYY-MM-DD | YYYY-MM-DD | +5 d |
| G5 Go-live | YYYY-MM-DD | YYYY-MM-DD | 0 d |
| G6 Closure | YYYY-MM-DD | YYYY-MM-DD | 0 d |

### 3.3 Cost

| Category | Budget | Actual | Variance | Notes |
|---|---|---|---|---|
| Internal labor | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | |
| External vendors | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | |
| Infrastructure and licenses | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | |
| Contingency used | {{AMOUNT}} | {{AMOUNT}} | — | 70% used, mainly CRs |
| **Total** | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} | |

### 3.4 Quality

| Objective (quality plan) | Target | Result |
|---|---|---|
| QO-01 Severe production defects (3 months) | 0 Critical, <= 2 High | 0 Critical, 1 High |
| QO-02 Requirements verified | 100% Must | 100% |
| QO-04 Open Critical/High vulnerabilities | 0 | 0 |

## 4. Handover and Transition

| Item | Received by | Date | Evidence |
|---|---|---|---|
| System operations | Operations team | YYYY-MM-DD | Signed operations handover |
| Service level monitoring | Operations team | YYYY-MM-DD | Service level definition v1.0 |
| Open defects and known issues | Product team | YYYY-MM-DD | Backlog items {{IDS}} |
| Source code and documentation | Maintenance team | YYYY-MM-DD | Repository tag {{TAG}} |
| Benefits measurement | Business Owner | YYYY-MM-DD | Benefit tracking plan |

## 5. Administrative Closure

> 📝 **Guidance:** Confirm that nothing is left open that keeps costs running or creates liability.

- [ ] All contracts closed; final invoices paid; vendor performance evaluated.
- [ ] Project accounts and cost codes closed.
- [ ] Team members released and performance feedback given.
- [ ] Temporary environments, accounts, and access rights removed.
- [ ] Project records archived at {{ARCHIVE_LOCATION}} with retention period {{YEARS}} years.
- [ ] Open risks and issues closed or formally transferred to an owner outside the project.

## 6. Key Lessons Learned

Top lessons (full list in the [Lessons learned register](lessons-learned.md)):

| ID | Lesson | Recommendation |
|---|---|---|
| LL-001 | Business user availability drove the G1 delay | Fix workshop slots at G0 |
| LL-004 | Early interface prototype prevented integration defects | Make prototypes mandatory for new interfaces |

## 7. Outstanding Items

| # | Item | Owner after closure | Due |
|---|---|---|---|
| 1 | Release 2 scope (2 deferred requirements) | Product Owner | YYYY-MM-DD |

## 8. Closure Approval

| Role | Name | Date | Signature / approval record |
|---|---|---|---|
| Sponsor | | | |
| Business Owner | | | |
| Operations Lead | | | |
| Project Manager | | | |
