# Non-Functional Requirements: AOMS — Aozora Online Order Management System (excerpt)

[English](02-non-functional-requirements.md) | [日本語](02-non-functional-requirements.ja.md)

> Filled-in example for the fictional AOMS project. Template: [non-functional-requirements.md](../../phases/02-requirements/templates/non-functional-requirements.md).

| Item | Value |
|---|---|
| Document ID | AOMS-REQ-002 |
| Version | 1.0 |
| Status | Approved |
| Author | Watanabe (Architect) |
| Reviewers | Yamamoto (Ops lead), Nakamura (Security lead), Kobayashi (QA lead) |
| Approver | Ito (Business owner) |
| Last updated | 2027-03-26 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-02-19 | Watanabe | Initial draft using the IPA grade checklist |
| 0.9 | 2027-03-15 | Watanabe | Service hours narrowed to 06:00–22:00; availability target 99.5% agreed with sponsor (cost trade-off) |
| 1.0 | 2027-03-26 | Watanabe | Baselined at G1 |

## 1. Introduction

This document defines the non-functional requirements of AOMS (fictional). It is an excerpt: each section shows the key rows. Workload basis for all performance targets: morning peak 08:00–10:00 JST, 300 orders per hour, 200 concurrent users.

### 1.1 Mapping to IPA Non-Functional Requirements Grade

| IPA category | Main sections in this document |
|---|---|
| Availability | 4. Reliability |
| Performance / scalability | 3. Performance efficiency |
| Operability / maintainability | 7. Maintainability, 10. Operations and support |
| Migration | 11. Migration |
| Security | 6. Security |
| System environment / ecology | 8. Flexibility (portability), 12. System environment |

### 1.2 Reference Model System

| Item | Value |
|---|---|
| Selected IPA model system | Model 2: system with limited impact on society |
| Rationale | B2B and internal users; an outage delays orders and revenue but fax / phone ordering remains as a fallback |

## 2. Functional Suitability

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-FS-01 | Functional correctness | Order totals use decimal arithmetic and the same rounding as ERP. | 0 differences against ERP for 10,000 test orders | External integration test |
| NFR-FS-02 | Functional correctness | Cut-off decisions use the server clock in JST, not the client clock. | 0 orders accepted after cut-off in boundary tests | System test |

## 3. Performance Efficiency

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-PE-01 | Time behaviour | Page response time at peak (customer screens) | p95 ≤ 2.0 s | Performance test |
| NFR-PE-02 | Time behaviour | Order submit API (POST /orders) at peak | p95 ≤ 1.0 s | Performance test |
| NFR-PE-03 | Capacity | Peak throughput | 300 orders/hour sustained 08:00–10:00, with bursts of 3× for 10 minutes | Performance test |
| NFR-PE-04 | Capacity | Concurrent users | 200 users at peak | Performance test |
| NFR-PE-05 | Resource utilization | CPU utilization at peak | ≤ 70% average per API container | Performance test |
| NFR-PE-06 | Capacity (scalability) | Growth headroom | 2× peak volume by scaling out, without code change | Performance test (scalability run) |

## 4. Reliability (Availability)

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-RE-01 | Availability | Service hours | 06:00–22:00 JST every day; maintenance outside service hours | Operations design review |
| NFR-RE-02 | Availability | Availability (SLO) within service hours | 99.5% per month | Monitoring after release |
| NFR-RE-03 | Fault tolerance | Single component failure | No outage on single container or zone failure; ERP outage does not stop order intake (queued) | Failover test |
| NFR-RE-04 | Recoverability | Recovery time objective (RTO) | 4 hours | DR test |
| NFR-RE-05 | Recoverability | Recovery point objective (RPO) | 15 minutes | Backup / restore test |

## 5. Interaction Capability (Usability)

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-UX-01 | Learnability | A new customer user can place a first order without training | 90% task success in usability test (n = 8, restaurant and hotel staff) | Usability test |
| NFR-UX-02 | Inclusivity / accessibility | Web accessibility of customer screens | WCAG 2.2 level AA | Accessibility audit |
| NFR-UX-03 | User error protection | Cancel and bulk-delete actions require confirmation | 100% of such actions | Design review |
| NFR-UX-04 | Supported clients | Browsers | Latest 2 versions of Chrome, Edge, Safari (incl. iPadOS) | System test |

## 6. Security

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-SE-01 | Authenticity | Authentication | MFA for sales-admin and system administrators; customer password policy per company standard; optional MFA for customers | Security test |
| NFR-SE-02 | Confidentiality | Encryption | TLS 1.2+ in transit; encryption at rest for database, backups, and queue | Design review |
| NFR-SE-03 | Integrity | Input validation and output encoding | 0 open High / Critical findings at G4 | Vulnerability assessment |
| NFR-SE-04 | Accountability | Audit logging | Who / when / what for all order and user changes; retain 7 years; tamper-evident | Security test |
| NFR-SE-05 | Confidentiality | Access control | Role-based; customers access only their own company's orders and users (object-level checks on every API) | Security test |
| NFR-SE-06 | Compliance | Verification standard | OWASP ASVS Level 2 | Security test |

## 7. Maintainability

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-MA-01 | Modularity | ERP, carrier, and e-mail integrations isolated behind adapters | Design review confirms adapter layer | Design review |
| NFR-MA-02 | Testability | Automated test coverage | Line coverage ≥ 80% for domain and application layers | CI report |
| NFR-MA-03 | Modifiability | Configuration change without redeploy | Cut-off time, business calendar, exception thresholds configurable | System test |

## 8. Flexibility (Portability)

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-FL-01 | Installability | Environment build automation | All environments built by infrastructure as code | Release rehearsal |
| NFR-FL-02 | Adaptability | Container-based deployment | API runs as containers on the managed container service | Design review |

## 9. Compatibility

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-CO-01 | Interoperability | ERP integration format | JSON, UTF-8, ISO 8601 timestamps with offset | External integration test |
| NFR-CO-02 | Interoperability | Carrier API | Carrier API v3; retries must not create duplicate shipment requests | External integration test |

## 10. Operations and Support

| ID | Item | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-OP-01 | Monitoring | Service, queue depth, and resource monitoring | Alert within 5 min of SLO breach or queue backlog > 100 messages | Operations test |
| NFR-OP-02 | Backup | Backup frequency and retention | Daily snapshot + continuous log (point-in-time recovery); keep 35 days | Restore test |
| NFR-OP-03 | Support hours | Help desk and on-call | Customer help desk 06:00–22:00 (sales admin); on-call during service hours for Sev1 / Sev2 | Operations design review |
| NFR-OP-04 | Data retention | Order and audit data | 7 years; archive after 2 years | Design review |

## 11. Migration

| ID | Item | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-MG-01 | Migration method | Cutover approach | Weekend cutover on 2028-01-09; ERP interface switched on in the ERP Sunday maintenance window (≤ 6 hours) | Migration rehearsal |
| NFR-MG-02 | Data volume | Data to be migrated | 800 companies, about 2,400 users, about 24,000 favorites lines; reconciliation 100% | Migration rehearsal |

## 12. System Environment and Ecology

| ID | Item | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-EN-01 | Location | Data residency | All data stored in Japan regions | Design review |
| NFR-EN-02 | Sustainability | Resource efficiency | API scales in outside the morning peak; non-production environments stopped 22:00–07:00 and at weekends | Operations review |

## 13. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-NFR-01 | Region-level DR not required (fax fallback); re-evaluate one year after go-live | Sato | 2029-01-31 |

## 14. Approval

| Role | Name | Date |
|---|---|---|
| Business owner | Ito | 2027-03-26 |
| Operations lead | Yamamoto | 2027-03-26 |
| Security lead | Nakamura | 2027-03-26 |
