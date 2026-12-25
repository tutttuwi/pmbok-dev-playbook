# Review Checklist: Basic Design

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the [basic design document](../templates/basic-design-document.md), [architecture decision records](../templates/architecture-decision-record.md), [screen specification](../templates/screen-specification.md), [interface specification](../templates/interface-specification.md), [data model](../templates/data-model.md), and [network design](../templates/network-design.md). Follow the [review process](../../../docs/review-process.md).

- **Priority:** `Must` = required to pass the gate; `Should` = strongly recommended.
- **Result:** `OK` / `NG` / `N/A` (give a reason for `N/A` in Notes).

## 1. Completeness and Traceability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-01 | Every approved functional requirement is mapped to at least one function, screen, interface, or batch in the traceability matrix. | Must | | |
| BD-02 | Every non-functional requirement has a design approach in the basic design document. | Must | | |
| BD-03 | No design element exists without a requirement (no scope added by design). | Must | | |
| BD-04 | Screen list, report list, batch list, and interface list are complete and uniquely identified. | Must | | |
| BD-05 | Cross-cutting topics (authentication, authorization, logging, error handling, messages) are designed. | Must | | |

## 2. Architecture

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-06 | System context and container diagrams show all users, external systems, containers, and protocols. | Must | | |
| BD-07 | At least two architecture options were evaluated against NFRs, cost, skills, and operability. | Should | | |
| BD-08 | Critical NFRs (performance, availability, RTO/RPO) are supported by evidence: sizing calculation, spike result, or vendor SLA. | Must | | |
| BD-09 | Single points of failure are identified and either eliminated or accepted with rationale. | Must | | |
| BD-10 | Selected technologies are on the approved list (or an exception is approved) and within support lifetime for the planned operating period. | Must | | |
| BD-11 | Significant decisions are recorded as ADRs with context, options, decision, and consequences; status is Accepted. | Must | | |
| BD-12 | Scalability for the expected growth (e.g. 3 years) is addressed. | Should | | |

## 3. Screen Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-13 | The screen transition diagram covers all screens, including error, timeout, and logout paths. | Must | | |
| BD-14 | Each input item has type, length, required flag, initial value, and validation rule defined. | Must | | |
| BD-15 | Messages have IDs and wording, and the conditions under which they are shown are defined. | Should | | |
| BD-16 | Screens follow common UI rules and the design system; accessibility targets (e.g. WCAG 2.2 AA) are reflected. | Should | | |
| BD-17 | Screens were walked through with representative users and their feedback was resolved. | Must | | |
| BD-18 | Access control per screen and per item (role-based visibility) is defined. | Must | | |

## 4. External Interface Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-19 | Each interface specifies protocol, format, encoding, authentication, timing, and volume. | Must | | |
| BD-20 | Data item mapping between this system and the counterpart is defined for every item. | Must | | |
| BD-21 | Error handling, retry, timeout, idempotency, and duplicate handling are agreed for every interface. | Must | | |
| BD-22 | Counterpart availability, maintenance windows, rate limits, and change notification rules are agreed. | Should | | |
| BD-23 | Test environments and test data for external integration testing are agreed with dates. | Should | | |
| BD-24 | Every interface specification is approved by the counterpart system owner. | Must | | |

## 5. Data Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-25 | The logical data model represents business entities, not screens, and has no redundant entities. | Must | | |
| BD-26 | Primary keys, relationships, and cardinalities are defined and consistent with business rules. | Must | | |
| BD-27 | Code values and domains are defined; the same attribute has the same name and meaning across entities. | Should | | |
| BD-28 | The CRUD matrix shows that every entity is created, maintained, and deleted by some function. | Should | | |
| BD-29 | Volumes, growth, and retention are defined for every entity and are consistent with NFRs. | Must | | |

## 6. Security

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-30 | Data classification is defined, and personal/confidential data handling (encryption, masking) is designed. | Must | | |
| BD-31 | Authentication and authorization design meets the security requirements and the chosen ASVS level. | Must | | |
| BD-32 | Trust boundaries are identified, and a threat modeling session is planned or performed for high-risk flows. | Should | | |
| BD-33 | Secrets management and audit logging design are defined. | Must | | |

## 7. Operability and Migration

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-34 | Monitoring, alerting, job scheduling, backup/restore, and release approaches are designed and reviewed by Ops. | Must | | |
| BD-35 | The migration approach (method, cutover, reconciliation, fallback) is defined. | Must | | |
| BD-36 | Environments (development, staging, production) and their data policies are defined. | Should | | |

## 8. Consistency and Document Quality

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-37 | IDs and names are consistent across basic design document, screen, interface, data model, and network design documents. | Must | | |
| BD-38 | Diagrams match the text and tables (no stale diagrams). | Should | | |
| BD-39 | Open issues have owners and due dates; none blocks detailed design. | Must | | |
| BD-40 | Test planning for external integration test and system test can start from this design (verifiable design). | Should | | |

## 9. Network Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| BD-41 | Network diagrams show all sites, devices or cloud nodes, and external connections, and are rendered from a text source kept in the repository. | Must | | |
| BD-42 | Subnets do not overlap with each other or with connected networks, and leave room for the expected growth. | Must | | |
| BD-43 | Every allowed communication flow has a source, destination, protocol, port, and purpose; all other flows are denied. | Must | | |
| BD-44 | Every external interface in the interface list has a matching communication flow. | Must | | |
| BD-45 | The effect of each link and device failure is analyzed; accepted single points of failure have a reason and an approver. | Must | | |
| BD-46 | Bandwidth covers the peak demand derived from the NFRs. | Should | | |
| BD-47 | Diagrams in public or shared repositories contain no real public addresses, credentials, or confidential device details. | Must | | |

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
