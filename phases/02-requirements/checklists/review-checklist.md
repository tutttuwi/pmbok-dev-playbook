# Review Checklist: Requirements Analysis and Definition

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the [requirements definition](../templates/requirements-definition.md), [non-functional requirements](../templates/non-functional-requirements.md), [use case specifications](../templates/use-case-specification.md), and [traceability matrix](../templates/requirements-traceability-matrix.md). Follow the [review process](../../../docs/review-process.md).

- **Priority:** `Must` = required to pass the gate; `Should` = strongly recommended.
- **Result:** `OK` / `NG` / `N/A` (give a reason for `N/A` in Notes).

## 1. Completeness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-01 | All actors and user groups (including administrators, Ops, and external systems) are identified with estimated numbers. | Must | | |
| REQ-02 | The to-be business flow covers normal, exception, month-end/year-end, and cancellation cases. | Must | | |
| REQ-03 | Every high-level requirement from the charter is refined into one or more requirements or explicitly deferred. | Must | | |
| REQ-04 | Data requirements include main entities, volumes, growth, retention period, and data owner. | Must | | |
| REQ-05 | External interfaces list counterpart, direction, data, frequency, and timing. | Must | | |
| REQ-06 | Screens, reports, notifications, and batch processes required by the business are listed. | Should | | |
| REQ-07 | Migration requirements (data, users, parallel run, cutover) are defined. | Must | | |
| REQ-08 | All IPA non-functional grade categories (availability, performance/scalability, operability/maintainability, migration, security, system environment/ecology) are addressed or marked N/A with a reason. | Must | | |

## 2. Correctness and Clarity

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-09 | Each requirement expresses a single need and uses "shall" (or equivalent) consistently. | Should | | |
| REQ-10 | No ambiguous words without measures (e.g. "fast", "easy", "appropriate", "as needed", "etc."). | Must | | |
| REQ-11 | Requirements describe what is needed, not how it is implemented (no premature design decisions). | Should | | |
| REQ-12 | Business rules are stated explicitly with conditions and calculation formulas, including rounding and boundary values. | Must | | |
| REQ-13 | Terms are defined in a glossary and used consistently across documents. | Should | | |

## 3. Consistency

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-14 | No conflicts exist between requirements (e.g. functional rule vs. NFR, or between departments). | Must | | |
| REQ-15 | Volumes in data requirements, use case frequencies, and performance targets are consistent. | Must | | |
| REQ-16 | Requirements are consistent with the charter's scope; out-of-scope items have not crept in. | Must | | |

## 4. Verifiability and Testability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-17 | Every Must requirement has an objective acceptance criterion. | Must | | |
| REQ-18 | Every non-functional requirement has a measurable target and a verification method/phase. | Must | | |
| REQ-19 | Performance targets specify percentile, load conditions, and measurement point. | Must | | |
| REQ-20 | Acceptance scenarios for key use cases are written in Given/When/Then form. | Should | | |

## 5. Traceability and Prioritization

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-21 | Every requirement has a unique ID, source, owner, and priority. | Must | | |
| REQ-22 | Every requirement traces back to a business objective; there are no orphan requirements. | Must | | |
| REQ-23 | Prioritization (MoSCoW) is realistic; Must requirements fit within the approved budget and schedule. | Must | | |
| REQ-24 | The traceability matrix has columns prepared for design and test references. | Should | | |

## 6. Feasibility

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-25 | The architect has confirmed technical feasibility of demanding requirements (e.g. availability, response time). | Must | | |
| REQ-26 | Dependencies on external parties (APIs, data provision) have confirmed availability dates. | Must | | |
| REQ-27 | Cost-driving NFRs (e.g. DR, 24/7 support) have been confirmed by the sponsor with cost impact. | Should | | |

## 7. Security, Privacy, and Compliance

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-28 | Personal and confidential data are identified with classification and handling rules. | Must | | |
| REQ-29 | Authentication, authorization (roles), and audit logging requirements are defined. | Must | | |
| REQ-30 | Applicable laws, regulations, and internal policies are listed and mapped to requirements. | Must | | |
| REQ-31 | The Security team has reviewed and agreed on the security requirements and verification level (e.g. OWASP ASVS level). | Should | | |

## 8. Operability and Usability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-32 | Service hours, planned maintenance windows, and support hours are defined. | Must | | |
| REQ-33 | Backup, RTO, and RPO are defined and agreed with Ops. | Must | | |
| REQ-34 | Monitoring and alerting needs are defined at the level of service objectives. | Should | | |
| REQ-35 | Accessibility and supported client environments (browsers, devices) are specified. | Should | | |

## 9. Stakeholder Agreement and Control

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-36 | Representative end users (not only managers) participated in elicitation and validation. | Must | | |
| REQ-37 | Open issues and TBDs have an owner and due date; none blocks basic design for Must items. | Must | | |
| REQ-38 | The business case and estimates were re-validated against the defined requirements. | Should | | |
| REQ-39 | The change control procedure for the requirements baseline is defined and communicated. | Must | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Review type | Walkthrough / Formal review / Phase-gate review |
| Reviewed documents and versions | |
| Reviewers | |
| Defects: Critical / Major / Minor | / / |
| Open `Must` items | |
| Decision | Pass / Conditional pass / Fail |
| Conditions and follow-up actions | |
