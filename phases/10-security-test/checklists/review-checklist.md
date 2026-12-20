# Security Test Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the [threat model](../templates/threat-model.md), the [security test plan](../templates/security-test-plan.md), and the [vulnerability assessment report](../templates/vulnerability-assessment-report.md). Follow the [review process](../../../docs/review-process.md).

## 1. Threat Model (Completeness and Correctness)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-01 | The data flow diagram matches the approved basic design, including every external interface and data store. | Must | | |
| SEC-02 | Trust boundaries are drawn and every flow crossing a boundary is numbered. | Must | | |
| SEC-03 | Protected assets are listed with information classification and owner. | Must | | |
| SEC-04 | STRIDE has been applied to every element and flow that crosses a trust boundary. | Must | | |
| SEC-05 | Each threat has a likelihood, impact, and risk rating using the agreed scale. | Should | | |
| SEC-06 | Each High-rated threat has at least one mitigation and at least one verification test ID. | Must | | |
| SEC-07 | Assumptions and residual risks are recorded, and accepted residual risks are linked to the risk register. | Must | | |

## 2. Scope and Authorization

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-08 | In-scope targets are identified by exact hostname, URL, API base path, repository, or image tag. | Must | | |
| SEC-09 | Out-of-scope assets are listed explicitly with reasons (e.g. production, third-party services). | Must | | |
| SEC-10 | Written authorization is signed by the system owner before any active testing starts. | Must | | |
| SEC-11 | The hosting / cloud provider's testing policy has been checked and notification made where required. | Must | | |
| SEC-12 | Rules of engagement define the test window, source IPs, prohibited techniques, rate limits, and emergency stop contact. | Must | | |
| SEC-13 | Evidence handling (storage location, access control, retention, deletion) is defined. | Must | | |
| SEC-14 | For external testers, contract terms cover confidentiality, data handling, and liability. | Should | | |

## 3. Test Plan and Coverage

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-15 | The OWASP ASVS level is stated and justified by data sensitivity and exposure. | Must | | |
| SEC-16 | All test types (SAST, SCA/SBOM, secrets, IaC, container, DAST, manual test, configuration review) are planned or their omission is justified. | Must | | |
| SEC-17 | Every OWASP WSTG category is mapped to a method or marked N/A with a reason. | Must | | |
| SEC-18 | Authorization tests use separate accounts per role and per tenant to cover horizontal and vertical access. | Must | | |
| SEC-19 | Business logic tests are derived from the use cases with the highest business impact. | Should | | |
| SEC-20 | Test data contains no real personal data. | Must | | |
| SEC-21 | The test environment matches production in middleware versions, configuration, and network controls; differences are listed. | Should | | |
| SEC-22 | Severity scale (CVSS version) and remediation SLA are defined and agreed with the system owner. | Must | | |

## 4. Execution and Evidence

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-23 | All scans were run against the release candidate build, identified by build ID or image digest. | Must | | |
| SEC-24 | Tool names, versions, and rule sets are recorded so results are reproducible. | Should | | |
| SEC-25 | Secrets scanning covered the full repository history, not only the latest commit. | Must | | |
| SEC-26 | An SBOM was generated in a standard format (SPDX or CycloneDX) for the release candidate. | Must | | |
| SEC-27 | Deviations from the plan (skipped targets, shortened windows) are documented with impact. | Must | | |
| SEC-28 | Critical findings were reported within the agreed notification time, before the final report. | Must | | |

## 5. Findings Quality

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-29 | Findings are de-duplicated and false positives are removed with a recorded reason. | Must | | |
| SEC-30 | Each finding has a CVSS vector string, not only a score, and the CVSS version is stated. | Must | | |
| SEC-31 | Each finding references a CWE and a WSTG / ASVS item where applicable. | Should | | |
| SEC-32 | Each finding describes impact in business terms and gives a concrete recommendation. | Must | | |
| SEC-33 | The report contains no weaponized exploit code and no real credentials or personal data. | Must | | |
| SEC-34 | Each finding has an owner and a due date consistent with the SLA. | Must | | |

## 6. Remediation and Risk Acceptance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-35 | There are zero open Critical findings. | Must | | |
| SEC-36 | Every open High finding has approved risk acceptance by an approver with sufficient authority. | Must | | |
| SEC-37 | Every fixed finding has been retested and the retest result and date are recorded. | Must | | |
| SEC-38 | A regression scan was run after fixes to confirm no new issues were introduced. | Should | | |
| SEC-39 | Each risk acceptance has compensating controls, an expiry date, and an entry in the risk register. | Must | | |
| SEC-40 | Known exploited vulnerabilities (e.g. CISA KEV listed) are not left open regardless of CVSS score. | Must | | |

## 7. Traceability and Handover

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| SEC-41 | Security requirements trace to threats, test cases, and results in the requirements traceability matrix. | Should | | |
| SEC-42 | Lessons (e.g. recurring weakness types) are fed back to coding standards and CI rules. | Should | | |
| SEC-43 | Open Medium / Low findings, SBOM, and risk acceptances are handed over to operations vulnerability management. | Must | | |
| SEC-44 | Test accounts, tools, and temporary firewall or WAF exceptions are removed after the test window. | Must | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers | |
| Documents reviewed (ID / version) | |
| Defects found (Critical / High / Medium / Low) | 0 / 0 / 0 / 0 |
| Decision | Approved / Approved with conditions / Rework required |
| Conditions / follow-up actions | |
