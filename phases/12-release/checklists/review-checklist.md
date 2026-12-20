# Release Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the release plan, release runbook, release notes, and operations handover document before the rehearsal, and again at hypercare exit (section 7). For the Go/No-Go meeting itself, use the [go-live checklist](go-live-checklist.md).

- Priority: `Must` = blocking; `Should` = fix or justify.
- Result: `OK`, `NG`, or `N/A` (state the reason in Notes).

## 1. Release Strategy and Plan

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-01 | The release strategy (big bang, phased, blue-green, canary, feature flags) is stated with a rationale tied to risk and business constraints. | Must | | |
| REL-02 | The release scope is identified by version number, artifact hash, and the list of included change requests and defect fixes. | Must | | |
| REL-03 | Backward compatibility needs (database schema, API versions, message formats) for coexistence or rollback are identified and tested. | Must | | |
| REL-04 | The cutover window, change freeze period, and service outage are agreed with the business owner and recorded. | Must | | |
| REL-05 | Go/No-Go decision makers, criteria, and meeting date are defined in the release plan. | Must | | |
| REL-06 | Release-specific risks are in the risk register with owners and responses. | Should | | |
| REL-07 | Dependencies on partner systems, vendors, and other releases on the same date are identified and confirmed. | Must | | |

## 2. Runbook Quality

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-08 | Every step has a step number, planned time, operator, command or action, expected result, and verification method. | Must | | |
| REL-09 | Commands are complete and copy-pasteable; no "as usual" or undefined references. | Must | | |
| REL-10 | Every changing step has a matching rollback step. | Must | | |
| REL-11 | Planned times are based on rehearsal actuals, with buffer stated explicitly. | Must | | |
| REL-12 | Named operators and backups are assigned for every role, and contact details are confirmed. | Must | | |
| REL-13 | Privileged access for the cutover follows the approved access procedure and is time-limited. | Must | | |
| REL-14 | Pre-checks (backup taken and restore-verified, monitoring ready, alert suppression set) are listed before T. | Must | | |
| REL-15 | Smoke tests and business verification scenarios are defined with pass criteria and named verifiers. | Must | | |

## 3. Rollback and Decision Points

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-16 | Rollback criteria are measurable (e.g. reconciliation difference > 0, health check failure > 15 min). | Must | | |
| REL-17 | Decision points are fixed in time, and the latest rollback start time is calculated from the rollback duration. | Must | | |
| REL-18 | The point of no return is defined, and the fix-forward approach after it is described. | Must | | |
| REL-19 | The full rollback was rehearsed and its actual duration fits within the window. | Must | | |
| REL-20 | The decision maker for each decision point is named, with a deputy. | Must | | |

## 4. Data Migration Cutover

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-21 | Migration was rehearsed with production-scale data, and duration was measured. | Must | | |
| REL-22 | Reconciliation checks (row counts, amount totals, checksums) are defined per table with expected values. | Must | | |
| REL-23 | The freeze of source data updates and the delta cut-off time are defined. | Must | | |
| REL-24 | Handling of data rejected during migration (error records) is defined, including owner and deadline. | Should | | |
| REL-25 | Personal or confidential data in migration files and logs is protected and deleted after use. | Must | | |

## 5. Communication and Release Notes

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-26 | Users, help desk, partners, and management are informed according to the communication plan (before, during, after). | Must | | |
| REL-27 | A status-reporting cadence for the cutover night (bridge, decision-point updates) is defined. | Should | | |
| REL-28 | Release notes describe new features, changes, fixes, and user actions in business language. | Must | | |
| REL-29 | Known issues with workarounds are listed and shared with the help desk before go-live. | Must | | |
| REL-30 | Deprecations and interface changes affecting partners have been notified with dates. | Should | | |

## 6. Hypercare

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-31 | Hypercare period, coverage hours, daily triage, and emergency fix path are defined. | Must | | |
| REL-32 | Hypercare exit criteria are measurable (open Sev 1/2 count, incident trend, handover status). | Must | | |
| REL-33 | Incident severity definitions and escalation paths match the operations design. | Should | | |

## 7. Operations Handover and Closing

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REL-34 | All operations documents (procedures, job schedule, DR, known issues) are delivered and accepted by Ops. | Must | | |
| REL-35 | Accounts and secrets are transferred through approved tools; personal project access is removed. | Must | | |
| REL-36 | Monitoring, alert routing, and SLO dashboards are reviewed and owned by Ops. | Must | | |
| REL-37 | Knowledge transfer sessions are completed, and Ops has handled real alerts or drills independently. | Should | | |
| REL-38 | Open defects and improvement items are transferred with owners and due dates. | Must | | |
| REL-39 | Handover acceptance is signed by the Ops lead and service owner. | Must | | |
| REL-40 | Lessons learned session is scheduled or held, and the project closure report is started. | Should | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewers | |
| Scope (documents and versions) | |
| Defects found | Critical: 0 / Major: 0 / Minor: 0 |
| Decision | Approved / Approved with conditions / Re-review required |
| Conditions / follow-up | |
