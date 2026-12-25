# AOMS — Aozora Online Order Management System (Example)

[English](README.md) | [日本語](README.ja.md)

> Aozora Trading Co., Ltd., its people, and all figures are fictional. This example shows how the playbook's templates are filled in across one project.

## 1. Project at a Glance

| Item | Content |
|---|---|
| Organization | Aozora Trading Co., Ltd. — wholesale distributor of food-service supplies |
| Problem | About 800 customer companies order by fax, e-mail, and phone; 40 sales-admin staff re-key 1,200 orders a day into the ERP (240 h/month, 3% entry errors) |
| Solution | AOMS: a B2B web ordering system integrated with the ERP and a carrier shipping API |
| Benefits | BEN-01 manual entry 240 → 40 h/month; BEN-02 error rate 3% → 0.5%; BEN-03 order cut-off 15:00 → 17:00 |
| Budget | JPY 180 million including 10% contingency reserve |
| Life cycle | Hybrid: phases 01–03 predictive, 04–07 in eight 2-week sprints, 08–12 predictive |
| Key roles | Sponsor Sato, PM Takahashi, business owner Ito, architect Watanabe, QA Kobayashi, operations Yamamoto, security Nakamura; SI partner Mirai Systems |

## 2. Timeline

```mermaid
gantt
    title AOMS milestones (fictional)
    dateFormat YYYY-MM-DD
    axisFormat %Y-%m
    section Upstream
    Concept                    :done, c, 2027-01-11, 2027-01-29
    G0 Concept approval        :milestone, 2027-01-29, 0d
    Requirements               :done, r, 2027-02-01, 2027-03-26
    G1 Requirements baseline   :milestone, 2027-03-26, 0d
    Basic and detailed design  :done, d, 2027-03-29, 2027-06-18
    G2 Design baseline         :milestone, 2027-06-18, 0d
    section Build
    Sprints 1-8                :done, b, 2027-06-21, 2027-09-24
    G3 Build complete          :milestone, 2027-09-24, 0d
    section Test
    External, performance, security, system tests :done, t, 2027-09-27, 2027-12-17
    G4 Test complete           :milestone, 2027-12-17, 0d
    section Release
    Go-No-Go G5                :milestone, 2028-01-07, 0d
    Cutover                    :crit, 2028-01-09, 1d
    Hypercare                  :h, 2028-01-11, 2028-02-10
    G6 Closure                 :milestone, 2028-02-25, 0d
```

## 3. Documents

| Phase | Document | Template |
|---|---|---|
| 01 Concept | [Project charter](01-project-charter.md) | [Project charter](../../phases/01-concept/templates/project-charter.md) |
| 01 Concept | [Business case](01-business-case.md) | [Business case](../../phases/01-concept/templates/business-case.md) |
| 02 Requirements | [Requirements definition (excerpt)](02-requirements-definition.md) | [Requirements definition](../../phases/02-requirements/templates/requirements-definition.md) |
| 02 Requirements | [Non-functional requirements (excerpt)](02-non-functional-requirements.md) | [Non-functional requirements](../../phases/02-requirements/templates/non-functional-requirements.md) |
| 03 Basic Design | [Basic design document (excerpt)](03-basic-design-document.md) | [Basic design document](../../phases/03-basic-design/templates/basic-design-document.md) |
| 03 Basic Design | [ADR-001 Asynchronous ERP integration](03-adr-001-async-erp-integration.md) | [Architecture decision record](../../phases/03-basic-design/templates/architecture-decision-record.md) |
| 03 Basic Design | [Network design (excerpt)](03-network-design.md) | [Network design](../../phases/03-basic-design/templates/network-design.md) |
| 04 Detailed Design | [API specification (excerpt)](04-api-specification.md) | [API specification](../../phases/04-detailed-design/templates/api-specification.md) |
| 06 Unit Test | [Unit test report](06-unit-test-report.md) | [Unit test report](../../phases/06-unit-test/templates/unit-test-report.md) |
| 08 External Integration Test | [External integration test report](08-external-integration-test-report.md) | [External integration test report](../../phases/08-external-integration-test/templates/external-integration-test-report.md) |
| 09 Performance Test | [Performance test report](09-performance-test-report.md) | [Performance test report](../../phases/09-performance-test/templates/performance-test-report.md) |
| 10 Security Test | [Vulnerability assessment report](10-vulnerability-assessment-report.md) | [Vulnerability assessment report](../../phases/10-security-test/templates/vulnerability-assessment-report.md) |
| 11 System Integration Test | [System test report](11-system-test-report.md) | [System test report](../../phases/11-system-integration-test/templates/system-test-report.md) |
| 12 Release | [Release runbook (excerpt)](12-release-runbook.md) | [Release runbook](../../phases/12-release/templates/release-runbook.md) |
| 12 Release | [Go-live checklist (filled)](12-go-live-checklist.md) | [Go-live checklist](../../phases/12-release/checklists/go-live-checklist.md) |
| 13 Operations | [Incident postmortem 2028-01-12](13-incident-postmortem.md) | [Incident postmortem](../../phases/13-operations/templates/incident-postmortem.md) |
| Project management | [Risk register (as of G2)](pm-risk-register.md) | [Risk register](../../management/templates/risk-register.md) |
| Project management | [Phase gate review record G1](pm-phase-gate-review-record-g1.md) | [Phase gate review record](../../management/templates/phase-gate-review-record.md) |
| Project management | [Status report (system test)](pm-status-report-sit.md) | [Status report](../../management/templates/status-report.md) |
| Project management | [Project closure report](pm-project-closure-report.md) | [Project closure report](../../management/templates/project-closure-report.md) |

## 4. Storyline

Follow these threads across documents to see how the project management practices connect:

| Thread | Where to look |
|---|---|
| ERP interface specification arrives late (risk R-01 materializes) | Risk register → ADR-001 (asynchronous integration with a mock) → external integration test report |
| Order cut-off moved to 17:00 (change request CR-003, +JPY 6 million, +2 weeks) | Business case (BEN-03) → requirements definition (FR-ORD-003) → status report → closure report |
| Duplicate shipment request after a carrier API timeout | External integration test report → API specification (idempotency key) |
| Order list p95 of 2.8 s in performance round 1 (missing index, N+1 query) | Performance test report → closure report lessons learned |
| Insecure direct object reference on the order detail API | Vulnerability assessment report → go-live checklist |
| ERP queue consumer stalls on the second business day | Incident postmortem → closure report |

---

[← Examples](../README.md) | [README](../../README.md)
