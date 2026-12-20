# Security Test Plan

[English](security-test-plan.md) | [日本語](security-test-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SEC-002 |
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

### 1.1 Objectives

> 📝 **Guidance:** State what the test must demonstrate, e.g. "Verify that {{SYSTEM_NAME}} meets OWASP ASVS Level 2 and that no Critical or High vulnerabilities remain open before release {{RELEASE}}."

### 1.2 Security requirements baseline

| Item | Value |
|---|---|
| OWASP ASVS level | Level 2 |
| Rationale for level | Internet-facing, handles customer personal data |
| Additional obligations | e.g. PCI DSS, personal data protection law, internal security policy |
| Threat model | {{PROJECT}}-SEC-001 v{{VERSION}} |

## 2. Scope

> 📝 **Guidance:** Be explicit. Anything not listed as in scope is out of scope. Identify assets by exact hostname, IP range, URL, API base path, repository, or image name.

### 2.1 In scope

| ID | Target | Type | Environment | Notes |
|---|---|---|---|---|
| SC-01 | `https://stg.example.com` | Web application | Staging | All screens incl. admin |
| SC-02 | `https://api.stg.example.com/v1` | REST API | Staging | OpenAPI spec v1.4 |
| SC-03 | `git repo: order-service` | Source code | CI | Branch `release/1.0` |
| SC-04 | `registry/order-service:1.0.0-rc2` | Container image | Registry | |

### 2.2 Out of scope

| Target | Reason |
|---|---|
| Production environment | Not authorized for active testing |
| Third-party payment gateway | Covered by provider's own attestation |
| Social engineering, physical access | Not part of this engagement |

## 3. Authorization and Rules of Engagement

> 📝 **Guidance:** No active testing (DAST, penetration test) may start until this section is signed. Check the hosting / cloud provider's penetration testing policy and notify them if required.

| Item | Value |
|---|---|
| System owner (authorizer) | {{NAME}}, {{TITLE}} |
| Testing party | Internal security team / {{VENDOR}} (contract no. {{NUMBER}}) |
| Test window | YYYY-MM-DD to YYYY-MM-DD, 09:00-19:00 local time |
| Source IP addresses of testers | {{IP_LIST}} |
| Permitted techniques | Automated scanning, manual testing of in-scope targets per WSTG |
| Prohibited techniques | Denial of service, load beyond agreed rate, social engineering, access to real personal data, persistence or lateral movement outside scope |
| Rate limit for scanners | Max {{N}} requests per second |
| Data handling | Findings are classified Confidential; evidence stored only in {{LOCATION}}; deleted after {{DAYS}} days |
| Emergency stop | Any party may stop testing; contact {{NAME}} {{PHONE}} |
| Critical finding notification | Report within 24 hours to PM and security owner, without waiting for the final report |

## 4. Test Approach

### 4.1 Test types

| Test type | Purpose | Target | Timing | Tool examples |
|---|---|---|---|---|
| SAST | Find insecure code patterns | Source code | Every merge + release candidate | Semgrep, CodeQL, SonarQube |
| SCA / SBOM | Find vulnerable or unlicensed dependencies; produce SBOM | Manifests, images | Every build | OWASP Dependency-Check, Trivy, Syft |
| Secrets scanning | Detect credentials in code and history | Repository, images | Every push + full history once | Gitleaks, TruffleHog |
| IaC scanning | Detect cloud misconfiguration before deploy | Terraform, Kubernetes manifests | Every merge | Checkov, tfsec, KICS |
| Container scanning | Find OS package vulnerabilities and bad image practices | Images | Every build | Trivy, Grype |
| DAST | Find runtime vulnerabilities from outside | Deployed web and API | Release candidate | OWASP ZAP, Burp Suite |
| Manual penetration test | Find logic, authentication, and authorization flaws | Web, API | Release candidate | Tester skill + proxy tool |
| Configuration review | Verify hardening of platform and middleware | TLS, headers, IAM, network | Release candidate | Checklist, CIS Benchmarks |

> Tools are examples only. Record the version and rule set actually used so results are reproducible.

### 4.2 WSTG coverage plan

> 📝 **Guidance:** Use OWASP WSTG categories as the basis of the manual test checklist. Mark N/A with a reason when a category does not apply.

| WSTG category | Planned | Method | Linked threats |
|---|---|---|---|
| Information gathering | Yes | Manual + DAST | — |
| Configuration and deployment management | Yes | Config review | TH-04 |
| Identity management | Yes | Manual | — |
| Authentication | Yes | Manual + DAST | TH-01 |
| Authorization | Yes | Manual (per role matrix) | TH-02 |
| Session management | Yes | Manual | — |
| Input validation | Yes | DAST + manual | — |
| Error handling | Yes | DAST | — |
| Weak cryptography | Yes | Config review | — |
| Business logic | Yes | Manual | TH-03 |
| Client-side | Yes | Manual | — |
| API testing | Yes | Manual + DAST | TH-02 |

## 5. Severity and Remediation SLA

| Severity | CVSS v4.0 / v3.1 | Remediation before release | SLA after release |
|---|---|---|---|
| Critical | 9.0-10.0 | Mandatory | 7 days |
| High | 7.0-8.9 | Mandatory or risk acceptance | 30 days |
| Medium | 4.0-6.9 | Plan in backlog | 90 days |
| Low | 0.1-3.9 | Backlog | Next release |

## 6. Environment and Prerequisites

- Test environment equivalent to production in middleware versions, configuration, and network controls.
- Test accounts: one per role (anonymous, customer A, customer B, operator, administrator) to test horizontal and vertical authorization.
- Masked or synthetic test data only.
- WAF in detection mode, or testers' IPs allow-listed, agreed with Ops (record which).
- Monitoring team informed of the test window to avoid false incident escalation.

## 7. Schedule

```mermaid
gantt
    title Security test schedule
    dateFormat YYYY-MM-DD
    section Preparation
    Threat model update       :a1, 2026-01-05, 3d
    Authorization signed      :milestone, m1, after a1, 0d
    section Execution
    Automated scans           :b1, after a1, 3d
    DAST                      :b2, after a1, 4d
    Manual penetration test   :b3, after b2, 5d
    section Closure
    Remediation               :c1, after b3, 7d
    Retest                    :c2, after c1, 3d
    Report and gate review    :c3, after c2, 2d
```

## 8. Entry, Suspension, and Exit Criteria

| Type | Criteria |
|---|---|
| Entry | Authorization signed; environment stable; integration test exit met |
| Suspension | Environment instability; unexpected impact on shared services; discovery of real personal data |
| Resumption | Cause resolved and confirmed by PM and security owner |
| Exit | No open Critical; no open High without approved risk acceptance; all fixes retested |

## 9. Roles and Communication

| Role | Name | Responsibility |
|---|---|---|
| Security test lead | | Plan, execute, report |
| System owner | | Authorize, accept risk |
| Tech lead | | Triage support, remediation |
| Ops contact | | Environment, monitoring, emergency stop |

## 10. Deliverables

- Vulnerability assessment report ({{PROJECT}}-SEC-003)
- Raw tool outputs and evidence (restricted access)
- SBOM (SPDX or CycloneDX)
- Updated threat model
