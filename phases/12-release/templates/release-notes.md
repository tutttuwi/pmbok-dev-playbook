# Release Notes

[English](release-notes.md) | [日本語](release-notes.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REL-003 |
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

> 📝 **Guidance:** Release notes have two audiences: users (what changes for me?) and support/operations (what do I need to know to help users?). Write sections 1-4 in business language. Keep technical detail in sections 5-7. Publish the user-facing part on the agreed channel at the time stated in the release plan.

## 1. Summary

| Item | Value |
|---|---|
| System | {{SYSTEM_NAME}} |
| Release version | v{{X.Y.Z}} |
| Release date | YYYY-MM-DD |
| Affected users | e.g. All sales staff; partner portal users |
| Service outage | e.g. YYYY-MM-DD 22:30-02:30 (TZ) |

One-paragraph summary of the purpose of this release and its main benefit to users.

## 2. New Features

| ID | Feature | Who benefits | How to use | Reference |
|---|---|---|---|---|
| FR-012 | Online order cancellation within 24 hours | Customers, call center | "My orders" > "Cancel" | User guide section 4.2 |

## 3. Changes to Existing Features

| ID | Change | Before | After | Action required by users |
|---|---|---|---|---|
| CHG-034 | Password policy | 8 characters | 12 characters, checked against breached list | Change password at next login |

## 4. Fixed Issues

| ID | Issue | Impact before fix |
|---|---|---|
| D-0456 | Invoice PDF shows wrong tax rate for reduced-rate items | Manual correction by accounting |

## 5. Known Issues and Workarounds

| ID | Issue | Workaround | Planned fix |
|---|---|---|---|
| D-0471 | CSV export over 100,000 rows times out | Filter by month and export in parts | v{{X.Y.Z+1}} |

> 📝 **Guidance:** Never hide known issues. Help desk must have them before users call.

## 6. Technical Changes (for operations and support)

| Area | Change | Notes |
|---|---|---|
| API | `/v2/orders` added; `/v1/orders` deprecated (removal YYYY-MM-DD) | Partner notification sent |
| Database | Columns added to `ORDERS`; migration script `V45__add_cancel.sql` | No downtime required |
| Configuration | New parameter `order.cancel.window.hours=24` | Default value applied |
| Batch jobs | New job `JOB-ORD-210` daily at 01:00 | Added to job schedule |
| Feature flags | `order_cancel` = ON for all users | Can be turned off without redeploy |
| Dependencies | Runtime updated to {{VERSION}} | Security fix |

## 7. Compatibility and Upgrade Notes

- Supported browsers / OS / client versions:
- Interface changes for partner systems and their required action:
- Data migration performed and its effect on reports:

## 8. Support and Contacts

| Topic | Contact | Hours |
|---|---|---|
| Usage questions | Help desk, ext. {{NNNN}} | Weekdays 9:00-18:00 |
| Incidents | Service desk portal | 24/7 |
| Hypercare (until YYYY-MM-DD) | Project triage channel | Weekdays 8:00-22:00 |
