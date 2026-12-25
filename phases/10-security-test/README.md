# Phase 10: Security (Vulnerability) Test

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Confirm, with evidence, that the system resists the threats identified for it and meets the security requirements agreed in requirements definition. The phase combines automated scanning across the delivery pipeline with focused manual testing, and ends with a risk-based decision: every finding is fixed and retested, or formally accepted by an accountable owner.

This is an **authorized, defensive** activity. All testing is performed only against systems in an agreed scope, under written authorization and rules of engagement.

Security testing is a non-functional verification paired with [Requirements Analysis and Definition](../02-requirements/README.md). It runs in parallel with, or just before, [System Integration Test](../11-system-integration-test/README.md), and its results feed the release decision.

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Executing; Monitoring and Controlling |
| Performance domains (8th) | Risk, Governance, Stakeholders, Scope |
| Knowledge areas (6th) | Quality, Risk, Procurement, Stakeholder, Integration |
| Principles most relevant | Embed quality into processes and deliverables; Be an accountable leader; Adopt a holistic view |

- **Risk:** each vulnerability is a risk with likelihood and impact. Findings are recorded in the [risk register](../../management/templates/risk-register.md) when they cannot be fixed before release, and residual risk is accepted only by the named risk owner.
- **Governance:** testing requires written authorization; risk acceptance follows a defined approval authority by severity. Neither is decided by the test team alone.
- **Procurement:** external penetration testers are engaged under a contract that fixes scope, confidentiality, data handling, and liability.
- **Embed quality:** security testing is not a single gate. SAST, SCA, and secrets scanning run on every change from implementation onward; this phase consolidates and completes them.

## 3. Entry Criteria

- Security requirements (including the selected OWASP ASVS level) are approved in the [non-functional requirements](../02-requirements/templates/non-functional-requirements.md).
- The [threat model](templates/threat-model.md) is drafted from the basic design and reviewed by the architect.
- The test target build is deployed to a dedicated, production-like environment; integration test exit criteria are met.
- Written authorization and rules of engagement are signed by the system owner (and the hosting / cloud provider, where its policy requires notice).
- Test accounts for each role, test data without real personal data, and tool licenses are available.
- Pipeline scans (SAST, SCA, secrets) are running and their baseline results are known.

## 4. Inputs

| Input | Source |
|---|---|
| Non-functional / security requirements, ASVS level | Phase 02 |
| Architecture, data flows, external interfaces | Phase 03 basic design |
| Network design (zones, communication flows) | Phase 03 basic design |
| API specifications, authentication and session design | Phase 04 detailed design |
| Source code, dependency manifests, IaC, container images | Phase 05 |
| Integration test results, known defects | Phases 07, 08 |
| Security policy, compliance obligations (e.g. PCI DSS, personal data protection law) | Organization |

## 5. Activities

```mermaid
flowchart TD
    A["Confirm security requirements and ASVS level"] --> B["Build or update threat model (STRIDE)"]
    B --> C["Define scope and rules of engagement"]
    C --> D{"Written authorization signed?"}
    D -- "No" --> C
    D -- "Yes" --> E["Plan tests and map to WSTG categories"]
    E --> F["Automated scans: SAST, SCA/SBOM, secrets, IaC, container"]
    E --> G["Dynamic scan (DAST) on test environment"]
    E --> H["Manual penetration test and configuration review"]
    F --> I["Triage and de-duplicate findings"]
    G --> I
    H --> I
    I --> J["Score severity (CVSS) and assign owner"]
    J --> K["Remediate within SLA"]
    K --> L["Retest and verify fix"]
    L --> M{"Open Critical / High?"}
    M -- "Yes, fixable" --> K
    M -- "Yes, cannot fix in time" --> N["Risk acceptance by risk owner"]
    M -- "No" --> O["Vulnerability assessment report"]
    N --> O
    O --> P["Quality gate review"]
```

### 5.1 Key activities

| # | Activity | Practical notes |
|---|---|---|
| 1 | Threat modeling | Draw the data flow diagram with trust boundaries, apply STRIDE per element, and derive test cases from the threats. Update it when the design changes. |
| 2 | Scope and rules of engagement | List in-scope hosts, URLs, APIs, and accounts; out-of-scope assets; test windows; prohibited techniques (e.g. denial of service, social engineering); emergency stop contact. |
| 3 | ASVS level selection | Level 1 for low-risk internal tools, Level 2 as the default for business systems handling personal data, Level 3 for high-value targets (payments, healthcare, critical infrastructure). |
| 4 | Automated testing | SAST, SCA with SBOM generation, secrets scanning, IaC and container image scanning in CI; DAST against the deployed test environment. |
| 5 | Manual testing | Penetration testing guided by OWASP WSTG categories, focused on authentication, authorization (horizontal / vertical), business logic, and session handling, where tools are weak. |
| 6 | Configuration review | TLS, HTTP security headers, cloud IAM, network exposure, logging, default accounts, debug features. |
| 7 | Triage and scoring | Remove false positives, merge duplicates, score with CVSS v4.0 (or v3.1 if the organization still uses it), adjust for environment and exploitability. |
| 8 | Remediation and retest | Fix within the SLA below, then retest the specific finding and run a regression scan. |
| 9 | Risk acceptance | Findings that cannot be fixed before release are accepted with compensating controls, an expiry date, and an approver whose authority matches the severity. |

### 5.2 Severity and remediation SLA (default)

| Severity | CVSS score | Before first release | After release (production) | Risk acceptance authority |
|---|---|---|---|---|
| Critical | 9.0-10.0 | Must fix; release blocked | 7 calendar days | Not allowed (exception: executive sponsor + CISO) |
| High | 7.0-8.9 | Must fix or accept | 30 days | CISO or security owner |
| Medium | 4.0-6.9 | Fix or plan in backlog | 90 days | System owner |
| Low | 0.1-3.9 | Backlog | Next planned release | Product owner |

> Tailor the SLA to the organization's vulnerability management policy. Count the SLA from the confirmed triage date, not the scan date.

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| Threat model | [threat-model.md](templates/threat-model.md) | Architect / Security |
| Security test plan (incl. rules of engagement) | [security-test-plan.md](templates/security-test-plan.md) | Security |
| Vulnerability assessment report | [vulnerability-assessment-report.md](templates/vulnerability-assessment-report.md) | Security |
| SBOM | Generated by the SCA tool (SPDX or CycloneDX) | Developers |
| Risk acceptance records | [risk-register.md](../../management/templates/risk-register.md) | PM |
| Review record | [review-checklist.md](checklists/review-checklist.md) | PMO / QA |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|---|
| Threat modeling | I | I | I | C | R | C | C | C | A |
| Authorization and rules of engagement | C | R | I | A | C | I | I | C | C |
| Security test plan | I | C | C | I | C | I | C | C | A/R |
| Automated scans in CI | I | I | I | I | A | R | I | C | C |
| DAST and manual penetration test | I | I | I | I | C | I | C | C | A/R |
| Triage and CVSS scoring | I | I | I | I | C | C | I | I | A/R |
| Remediation | I | C | I | I | A | R | I | C | C |
| Retest | I | I | I | I | I | C | C | I | A/R |
| Risk acceptance | C | R | C | A | C | I | I | C | C |
| Quality gate decision | A | R | R | C | C | I | I | C | C |

> The risk acceptance approver (A) changes by severity; see section 5.2.

## 8. Reviews and Quality Gate (exit criteria)

- The threat model and security test plan are reviewed with the [review checklist](checklists/review-checklist.md), following the [review process](../../docs/review-process.md).
- Exit criteria:
  - All planned test types are executed against the release candidate build, or the omission is approved.
  - Zero open Critical findings. Zero open High findings without approved risk acceptance.
  - All fixed findings are retested and closed with evidence.
  - Medium findings have an owner and a target date in the backlog.
  - SBOM is generated for the release candidate and has no known exploited vulnerabilities (e.g. CISA KEV listed) left open.
  - No secrets are detected in the repository history or build artifacts.
  - The vulnerability assessment report is approved and shared with operations for ongoing vulnerability management.

## 9. Metrics

| Metric | Definition | Typical target |
|---|---|---|
| Open findings by severity | Count of unresolved findings per severity at gate | Critical 0, High 0 (or accepted) |
| Mean time to remediate | Average days from triage to verified fix, per severity | Within SLA |
| SLA compliance rate | Findings fixed within SLA / total findings | ≥ 95% |
| Retest pass rate | Fixes passing the first retest / fixes retested | ≥ 90% |
| Threat coverage | Threats with at least one test case / threats in the model | 100% for High-rated threats |
| ASVS requirement coverage | Verified ASVS requirements / applicable requirements | 100% at the selected level |
| False positive rate | Findings closed as false positive / total tool findings | Tracked per tool for tuning |

## 10. Common Pitfalls

- Starting a penetration test without signed authorization or before the cloud provider policy is checked.
- Treating the DAST report as the security test; tools miss authorization and business logic flaws.
- Scanning a different build from the release candidate, so results do not match what ships.
- Reporting raw tool output with hundreds of unsorted items, so developers ignore the report.
- Using CVSS base score alone without considering exposure, data sensitivity, and compensating controls.
- Accepting risk without an expiry date, so "temporary" acceptances become permanent.
- Using production personal data in the test environment.
- Leaving test accounts, tools, or opened firewall rules in place after the test window.

## 11. Tailoring

| Situation | Tailoring |
|---|---|
| Small internal tool, ASVS Level 1 | Pipeline scans + DAST baseline + checklist-based configuration review; skip external penetration test. |
| Internet-facing system with personal data | ASVS Level 2, full scan set, manual test by an independent team. |
| Payment, healthcare, critical infrastructure | ASVS Level 3, third-party penetration test, regulatory evidence package. |
| Agile / continuous delivery | Run scans on every merge; schedule manual testing per major release or quarterly; keep the threat model as living documentation. |
| Package or SaaS adoption | Focus on configuration review, integration points, and vendor attestation (e.g. SOC 2 report). |

See [tailoring](../../docs/tailoring.md) for general rules.

## 12. References

- OWASP Application Security Verification Standard (ASVS)
- OWASP Web Security Testing Guide (WSTG)
- OWASP Top 10 and OWASP API Security Top 10
- FIRST Common Vulnerability Scoring System (CVSS) v4.0 / v3.1
- NIST Secure Software Development Framework (SSDF, SP 800-218)
- Microsoft STRIDE threat modeling approach
- IPA 「安全なウェブサイトの作り方」
- [Glossary](../../docs/glossary.md), [PMBOK mapping](../../docs/pmbok-mapping.md)

---

[← Previous phase](../09-performance-test/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase →](../11-system-integration-test/README.md)
