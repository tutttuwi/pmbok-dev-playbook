# Release Plan

[English](release-plan.md) | [日本語](release-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REL-001 |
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

## 1. Release Overview

| Item | Value |
|---|---|
| System | {{SYSTEM_NAME}} |
| Release ID / version | {{RELEASE_ID}} / v{{X.Y.Z}} |
| Artifact identifier | Image tag / build number / SHA-256 |
| Planned cutover window | YYYY-MM-DD hh:mm - YYYY-MM-DD hh:mm (TZ) |
| Service outage | None / hh:mm - hh:mm |
| Change request | {{CR_ID}} |
| Release manager | |

> 📝 **Guidance:** State scope in one paragraph: which features, which users, which interfaces change. Link the system test report and the change request.

## 2. Release Strategy

| Item | Decision | Rationale |
|---|---|---|
| Strategy | Big bang / Phased / Blue-green / Canary / Feature flags | e.g. Legacy cannot run in parallel; data shared |
| Waves (if phased/canary) | Wave 1: HQ users (5%), Wave 2: all domestic, Wave 3: overseas | |
| Feature flags | `new_checkout` off by default; opened per wave | |
| Coexistence with legacy | Read-only legacy kept for 30 days | |

> 📝 **Guidance:** Describe how the strategy limits blast radius, and what must be backward compatible (database schema, API versions, message formats).

## 3. Schedule and Milestones

```mermaid
gantt
    title Release milestones
    dateFormat YYYY-MM-DD
    section Preparation
    Release plan approved      :milestone, m1, 2026-03-02, 0d
    Rehearsal 1                :r1, 2026-03-05, 2d
    Rehearsal 2 (final)        :r2, 2026-03-12, 2d
    Change freeze              :f1, 2026-03-16, 7d
    section Decision
    Go/No-Go meeting           :milestone, m2, 2026-03-19, 0d
    section Cutover
    Production cutover         :c1, 2026-03-21, 1d
    section After release
    Hypercare                  :h1, 2026-03-22, 21d
    Handover acceptance        :milestone, m3, 2026-04-12, 0d
```

## 4. Go/No-Go Decision

### 4.1 Decision makers

| Role | Name | Decision right |
|---|---|---|
| Sponsor | | Final Go/No-Go |
| PM | | Recommends; owns conditions |
| Business owner | | Business readiness |
| Ops lead | | Operational readiness |
| Security lead | | Residual security risk |

### 4.2 Criteria

| # | Criterion | Evidence | Status |
|---|---|---|---|
| 1 | No open Severity 1/2 defects | Defect list as of {{DATE}} | Met / Not met |
| 2 | Final rehearsal completed within the window, including rollback | Rehearsal record | |
| 3 | UAT sign-off obtained | UAT approval | |
| 4 | Operations ready (monitoring, on-call, runbooks) | Go-live checklist | |
| 5 | Users and help desk informed | Communication log | |

### 4.3 Decision record

| Date | Decision | Conditions | Recorded by |
|---|---|---|---|
| YYYY-MM-DD | Go / Conditional Go / No-Go | e.g. Go if defect D-123 fix is verified by 18:00 | |

## 5. Rollback Policy

> 📝 **Guidance:** Fix rollback criteria and decision points **before** the release. During the night, people underestimate remaining work; the plan must decide for them.

| Decision point | Time (T = start) | Rollback if | Decision maker |
|---|---|---|---|
| DP1 after deployment | T+1:00 | Deployment or health check fails and cannot be fixed in 15 min | Release manager |
| DP2 after data migration | T+3:30 | Record count mismatch > 0, or migration not finished by T+3:30 | Release manager + Business owner |
| DP3 after smoke test | T+5:00 | Any critical business scenario fails | Sponsor (via PM) |
| Point of no return | T+6:00 | After this, fix forward only | Sponsor |

## 6. Data Migration Cutover

| Item | Value |
|---|---|
| Source / target | Legacy DB → new DB |
| Volume | e.g. 12 M rows, 80 GB |
| Method | Full load in advance + delta at cutover |
| Freeze of source updates | T-0:30 |
| Reconciliation | Row counts, amount totals, checksums per table |
| Rollback | Before DP2: restore; after DP2: reverse migration script |

## 7. Communication Plan for the Release

| When | Audience | Message | Channel | Owner |
|---|---|---|---|---|
| T-14 days | All users | Release date, outage, what changes | Email / portal | PM |
| T-3 days | Help desk | FAQ, known issues, escalation path | Briefing session | PM |
| T-0 start | Stakeholders | Cutover started | Chat bridge | Release manager |
| Each DP | Steering members | Status: on track / delayed / rollback | Chat bridge | Release manager |
| T+completion | All users | Service available, release notes | Email / portal | PM |

## 8. Hypercare

| Item | Value |
|---|---|
| Period | YYYY-MM-DD to YYYY-MM-DD (e.g. 3 weeks) |
| Coverage | Weekdays 8:00-22:00, on-call otherwise |
| Daily triage | 09:30, 15 min, PM + Tech Lead + Ops + Help desk |
| Fix path | Emergency change, deploy window daily 12:00 |
| Exit criteria | No Sev 1/2 open; incident trend decreasing for 5 business days; handover items accepted |

## 9. Risks Specific to the Release

| ID | Risk | Response | Owner |
|---|---|---|---|
| R-REL-01 | Data migration exceeds window | Pre-load 95% in advance; delta only at cutover | Tech Lead |

## 10. Approval

| Role | Name | Date | Signature |
|---|---|---|---|
| Sponsor | | | |
| PM | | | |
| Ops lead | | | |
