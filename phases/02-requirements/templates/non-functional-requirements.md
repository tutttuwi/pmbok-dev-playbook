# Non-Functional Requirements: {{SYSTEM_NAME}}

[English](non-functional-requirements.md) | [日本語](non-functional-requirements.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REQ-002 |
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

## 1. Introduction

> 📝 **Guidance:** This document is structured by the ISO/IEC 25010 product quality characteristics. Use the IPA non-functional requirements grade (非機能要求グレード) as a checklist so that no category is forgotten, and choose a model system level (e.g. "low impact on society", "high impact on society") as the starting point. Every item needs a measurable target and a verification method. Write "N/A" with a reason instead of deleting rows.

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
| Selected IPA model system | {{e.g. Model 2: system with limited impact on society}} |
| Rationale | {{e.g. Internal and B2B users; outage affects revenue but not public safety}} |

## 2. Functional Suitability

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-FS-01 | Functional correctness | Monetary calculations shall use decimal arithmetic with rounding per tax rules. | 0 rounding errors in test set of 10,000 orders | System test |

## 3. Performance Efficiency

> 📝 **Guidance:** State the workload (users, transactions, data volume) that the targets apply to. Use percentiles, not averages.

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-PE-01 | Time behaviour | Online screen response time under normal load | p95 ≤ 2.0 s, p99 ≤ 4.0 s | Performance test |
| NFR-PE-02 | Time behaviour | Nightly batch completion | Finishes within 01:00-04:00 window | Performance test |
| NFR-PE-03 | Capacity | Peak throughput | 50 orders/s for 15 minutes (month-end peak) | Performance test |
| NFR-PE-04 | Capacity | Concurrent users | 500 sessions | Performance test |
| NFR-PE-05 | Resource utilization | CPU utilization at peak | ≤ 70% average | Performance test |
| NFR-PE-06 | Capacity (scalability) | Growth headroom | Handles 3 years of growth (+30%/year) by scaling out | Design review, performance test |

## 4. Reliability (Availability)

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-RE-01 | Availability | Service hours | 24/7 except planned maintenance (Sun 02:00-05:00, monthly) | Operations design review |
| NFR-RE-02 | Availability | Availability (SLO) within service hours | 99.9% per month | Monitoring after release |
| NFR-RE-03 | Fault tolerance | Single component failure | No service outage on single node/zone failure | Failover test |
| NFR-RE-04 | Recoverability | Recovery time objective (RTO) | 1 hour (zone failure), 24 hours (region disaster) | DR test |
| NFR-RE-05 | Recoverability | Recovery point objective (RPO) | 5 minutes | Backup/restore test |

## 5. Interaction Capability (Usability)

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-UX-01 | Learnability | A new customer can place a first order without training | 90% task success in usability test (n ≥ 5) | Usability test |
| NFR-UX-02 | Inclusivity / accessibility | Web accessibility conformance | WCAG 2.2 level AA | Accessibility audit |
| NFR-UX-03 | User error protection | Destructive operations require confirmation | 100% of delete/cancel actions | Design review |
| NFR-UX-04 | Supported clients | Browsers | Latest 2 versions of Chrome, Edge, Safari | System test |

## 6. Security

> 📝 **Guidance:** Align with the organization's security policy and, for web systems, choose an OWASP ASVS verification level. Coordinate with the Security team.

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-SE-01 | Authenticity | Customer authentication | MFA required for administrators; password policy per company standard | Security test |
| NFR-SE-02 | Confidentiality | Encryption | TLS 1.2+ in transit; encryption at rest for personal data | Design review |
| NFR-SE-03 | Integrity | Input validation and output encoding | No High/Critical findings in vulnerability assessment | Security test |
| NFR-SE-04 | Accountability | Audit logging | Log who/when/what for all updates; retain 1 year; tamper-evident | Security test |
| NFR-SE-05 | Confidentiality | Access control | Role-based; customers can see only their own company's data | Security test |
| NFR-SE-06 | Compliance | Verification standard | OWASP ASVS level {{1/2/3}} | Security test |

## 7. Maintainability

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-MA-01 | Modularity | External integrations isolated behind adapters | Design review confirms adapter layer | Design review |
| NFR-MA-02 | Testability | Automated test coverage | Line coverage ≥ 80% for business logic | CI report |
| NFR-MA-03 | Modifiability | Configuration change without redeploy | Tax rate, business calendar configurable | System test |

## 8. Flexibility (Portability)

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-FL-01 | Installability | Environment build automation | All environments built by infrastructure as code | Release rehearsal |
| NFR-FL-02 | Adaptability | Container-based deployment | Runs on any conformant container runtime | Design review |

## 9. Compatibility

| ID | Sub-characteristic | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-CO-01 | Interoperability | ERP integration format | Character encoding UTF-8; date ISO 8601 | External integration test |

## 10. Operations and Support

| ID | Item | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-OP-01 | Monitoring | Service and resource monitoring | Alert within 5 min of SLO breach | Operations test |
| NFR-OP-02 | Backup | Backup frequency and retention | Daily full + continuous log; keep 35 days | Restore test |
| NFR-OP-03 | Support hours | Help desk and on-call | Help desk weekdays 9-18; on-call 24/7 for P1 | Operations design review |

## 11. Migration

| ID | Item | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-MG-01 | Migration method | Cutover approach | Big-bang over one weekend; downtime ≤ 12 hours | Migration rehearsal |
| NFR-MG-02 | Data volume | Data to be migrated | 2.5 million rows; reconciliation 100% | Migration rehearsal |

## 12. System Environment and Ecology

| ID | Item | Requirement | Target | Verification |
|---|---|---|---|---|
| NFR-EN-01 | Location | Data residency | All data stored in {{REGION}} | Design review |
| NFR-EN-02 | Sustainability | Resource efficiency | Non-production environments stopped outside business hours | Operations review |

## 13. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-NFR-01 | Confirm DR requirement (region-level) with sponsor due to cost impact | {{NAME}} | YYYY-MM-DD |

## 14. Approval

| Role | Name | Date |
|---|---|---|
| Business owner | | |
| Operations lead | | |
| Security lead | | |
