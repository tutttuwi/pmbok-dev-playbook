# Monthly Operations Report

[English](operations-report.md) | [日本語](operations-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-OPS-RPT-{{YYYYMM}} |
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

> 📝 **Guidance:** This report is the input to the monthly service review. Lead with the conclusion (section 1), show trends rather than single numbers (compare with the previous 3 months), and end with decisions requested. Freeze figures on the date defined in the service level definition.

## 1. Executive Summary

| Item | Value |
|---|---|
| Reporting period | YYYY-MM-01 to YYYY-MM-DD |
| Overall status | Green / Amber / Red |
| SLA met | Yes / No (items: ) |
| Major events | e.g. Sev 1 incident on MM-DD (50 min); release v2.4.0 |
| Decisions requested | e.g. Approve storage expansion; approve change freeze for peak season |

## 2. Service Level Results

| ID | Item | SLO | SLA | This month | Previous month | 3-month trend | Status |
|---|---|---|---|---|---|---|---|
| SL-01 | Availability | 99.9% | 99.5% | 99.85% | 99.97% | Down | Amber (SLO missed, SLA met) |
| SL-02 | Latency (< 500 ms) | 95% | 90% | 96.2% | 95.8% | Stable | Green |
| SL-03 | Batch completion by 06:00 | 99% | 97% | 100% | 100% | Stable | Green |
| SL-05 | Sev 1 response within 15 min | 100% | 95% | 100% | — | — | Green |

Error budget (SL-01, 28-day rolling): remaining {{N}}% → policy state: Healthy / Caution / At risk / Freeze.

## 3. Operations KPIs

| KPI | Definition | Target | This month | Previous month | Comment |
|---|---|---|---|---|---|
| Incidents (Sev 1 / 2 / 3 / 4) | Count by severity | Sev 1 = 0 | 1 / 2 / 9 / 14 | 0 / 1 / 11 / 12 | |
| MTTA | Mean time to acknowledge (Sev 1/2) | ≤ 15 min | 6 min | 8 min | |
| MTTR | Mean time to restore (Sev 1/2) | ≤ 4 h | 1 h 10 min | 2 h | |
| Repeat incidents | Incidents with known cause | 0 | 1 | 0 | Linked to PRB-0031 |
| Changes (success / total) | Without incident or rollback | ≥ 90% | 18 / 19 | 15 / 15 | 1 rollback |
| Emergency changes | Count | ≤ 2 | 1 | 0 | |
| Service requests | Fulfilled within target | ≥ 95% | 97% | 96% | |
| Postmortem actions | Closed by due date / due | ≥ 80% | 6 / 8 | 5 / 5 | |
| Alerts per on-call shift | Pages per shift | ≤ 2 | 1.4 | 1.1 | |
| Toil ratio | Manual repetitive work / ops work | < 50% | 42% | 45% | |

## 4. Incidents and Problems

| Incident ID | Severity | Summary | Duration | Root cause | Postmortem | Problem ID |
|---|---|---|---|---|---|---|
| INC-YYYY-0412 | Sev 1 | Order API errors after release | 50 min | Legacy data not handled | OPS-PM-007 | PRB-0031 |

```mermaid
pie title Incidents by cause (this month)
    "Application defect" : 9
    "Infrastructure" : 5
    "External partner" : 4
    "Operation error" : 2
    "Unknown" : 6
```

## 5. Changes and Releases

| Change ID | Type | Description | Date | Result |
|---|---|---|---|---|
| CHG-0210 | Normal | Release v2.4.0 | YYYY-MM-DD | Success |
| CHG-0215 | Emergency | Hotfix for INC-YYYY-0412 | YYYY-MM-DD | Success |

## 6. Capacity and Cost

| Resource | Usage | Threshold | Forecast (3 months) | Action |
|---|---|---|---|---|
| DB storage | 68% | 70% | 78% | Expansion request (decision requested) |
| Peak CPU (API) | 58% | 70% | 63% | None |
| Monthly run cost | {{AMOUNT}} | Budget {{AMOUNT}} | | |

## 7. Security and Compliance

| Item | Status |
|---|---|
| Vulnerability patches applied within policy | e.g. 12 / 12 (Critical within 7 days) |
| Access review | Completed / Due YYYY-MM-DD |
| Security events | e.g. 2 brute-force attempts blocked |
| Backup restore test | Last: YYYY-MM-DD, result |

## 8. Business Value (Benefits Tracking)

> 📝 **Guidance:** Track the benefits promised in the business case, so that operations shows whether the project delivered value.

| Benefit | Indicator | Baseline | Target | This month |
|---|---|---|---|---|
| Faster order processing | Average order lead time | 2 days | 4 hours | 5 hours |

## 9. Improvement Backlog

| ID | Improvement | Source | Owner | Due | Status |
|---|---|---|---|---|---|
| IMP-014 | Canary stage for order API | OPS-PM-007 AI-01 | Tech Lead | YYYY-MM-DD | In progress |

## 10. Next Month

- Planned changes and releases:
- Operational calendar events (freeze, peak, drills):
- Risks and points of attention:
