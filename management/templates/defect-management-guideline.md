# Defect Management Guideline

[English](defect-management-guideline.md) | [日本語](defect-management-guideline.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DMG-001 |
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

## 1. Purpose and Scope

> 📝 **Guidance:** This guideline defines one common way to record, classify, fix, verify, and analyze defects from the first review in phase 02 until the end of hypercare in phase 13. Agree on it before the first formal review so that metrics are comparable across phases. Production incidents after hypercare follow the incident process of operations.

- Applies to: review findings (phases 02-05) and test defects (phases 06-11), and defects found during release rehearsal and hypercare (12-13).
- Tool: {{DEFECT_TRACKER}}. Review findings may be recorded in review records and summarized in the tracker.
- Quality targets: see the [Quality management plan](quality-management-plan.md).

## 2. Severity Definitions

> 📝 **Guidance:** Severity is the technical impact on the system and is set by the reporter, confirmed in triage. It does not change because a fix is easy.

| Severity | Definition | Examples |
|---|---|---|
| Critical | System or key business function unusable; data loss or corruption; security breach; no workaround | Order data lost on save; authentication bypass; batch aborts and blocks next-day business |
| High | Major function fails or gives wrong results; workaround is difficult or costly | Wrong tax calculation for one product category; report totals incorrect |
| Medium | Function works with errors that have a reasonable workaround; non-critical NFR deviation | Sort order wrong on a list; response time 20% over target on a minor screen |
| Low | Cosmetic or minor usability issue; no functional impact | Typo in a label; misaligned field |

## 3. Priority Definitions

> 📝 **Guidance:** Priority is the order of fixing and is set in triage by the Test Lead with the PM and Business Owner. A Low-severity defect may have high priority (e.g. a wrong company name on the customer-facing screen).

| Priority | Definition | Target fix time |
|---|---|---|
| Urgent | Blocks testing or release; fix immediately | 1 working day |
| High | Fix in the current test cycle | 3 working days |
| Normal | Fix before the phase exit | Before phase gate |
| Low | Fix when convenient or defer with approval | Next release, if approved |

## 4. Defect Lifecycle

```mermaid
stateDiagram-v2
    state "New" as New
    state "Triaged" as Triaged
    state "In progress" as InProgress
    state "Fixed" as Fixed
    state "Ready for retest" as Retest
    state "Closed" as Closed
    state "Reopened" as Reopened
    state "Rejected" as Rejected
    state "Deferred" as Deferred
    [*] --> New
    New --> Triaged: severity, priority, owner set
    New --> Rejected: not a defect or duplicate
    Triaged --> InProgress: developer starts fix
    Triaged --> Deferred: CCB or BO approves deferral
    InProgress --> Fixed: fix and unit test done
    Fixed --> Retest: build deployed to test env
    Retest --> Closed: retest passed
    Retest --> Reopened: retest failed
    Reopened --> InProgress
    Deferred --> Triaged: re-planned
    Rejected --> [*]
    Closed --> [*]
```

| State | Owner | Exit condition |
|---|---|---|
| New | Reporter | Steps, expected vs actual result, evidence attached |
| Triaged | Test Lead | Severity, priority, owner, target build set |
| In progress / Fixed | Developer | Root cause and fix description entered; regression unit test added |
| Ready for retest | Tester | Fix deployed in identified build |
| Closed | Tester | Retest passed; related regression cases passed |
| Deferred | PM | Approved by Business Owner; listed in release notes as known issue |

## 5. Defect Record Fields

| Field | Required | Description |
|---|---|---|
| ID | Yes | Auto-numbered |
| Title | Yes | Short description of the symptom |
| Detected phase / activity | Yes | e.g. 07 Integration Test, test case IT-ORD-042 |
| Steps to reproduce, expected, actual | Yes | Including test data and environment |
| Severity / priority | Yes | Per sections 2 and 3 |
| Affected component / requirement ID | Yes | For traceability and density analysis |
| Injected phase | At fix | Phase in which the defect was introduced |
| Root-cause category | At fix | Per section 6 |
| Fix description and build | At fix | |

## 6. Root-Cause Categories

> 📝 **Guidance:** Record the injected phase and the root-cause category for every defect of Medium severity or higher. Analyze them at each phase end: many defects injected in requirements but found in system test indicate weak upstream reviews.

| Category | Description | Typical preventive action |
|---|---|---|
| Requirements: missing | Requirement not stated | Use case walkthroughs, NFR checklist |
| Requirements: ambiguous / wrong | Requirement unclear or incorrect | Acceptance criteria per requirement, examples |
| Design: logic | Design logic error | Design review with scenarios |
| Design: interface | Interface mismatch between components or systems | Interface spec review with both sides, contract tests |
| Coding: logic | Implementation does not match design | Code review, unit tests |
| Coding: standards | Violation of coding standards causing faults | Static analysis rules |
| Data | Wrong master / test / migration data | Data validation scripts |
| Environment / configuration | Environment or configuration error | Infrastructure as code, config review |
| Third-party | Fault in external product or service | Vendor escalation, version pinning |
| Test | Test case or expected result wrong (not a product defect) | Test spec review |

Phase containment example (defects by injected phase vs detected phase):

| Injected \ Detected | 02-04 Reviews | 05 Code review | 06 UT | 07 IT | 08 EIT | 11 SIT | 13 Ops |
|---|---|---|---|---|---|---|---|
| 02 Requirements | 40 | — | — | 3 | 1 | 6 | 1 |
| 03-04 Design | 55 | 4 | 6 | 12 | 4 | 3 | 0 |
| 05 Implementation | — | 90 | 120 | 25 | 3 | 4 | 1 |

## 7. Convergence (Exit) Criteria

> 📝 **Guidance:** A test phase may exit only when defects have converged, not only when all test cases have run. Plot cumulative detected defects against cumulative executed test cases or time: the curve should flatten (reliability growth curve).

| # | Criterion | Example threshold |
|---|---|---|
| 1 | All planned test cases executed | 100% (blocked cases justified) |
| 2 | Open Critical defects | 0 |
| 3 | Open High defects | 0, or deferred with Business Owner approval and workaround |
| 4 | New defects per week | <= 10% of the peak week for 2 consecutive weeks |
| 5 | No new Critical/High defects | In the last 5 working days of the phase |
| 6 | Cumulative defect curve | Flattened; actual within 20% of predicted total |
| 7 | Retest and regression of all fixes | Completed |

```mermaid
xychart-beta
    title "Cumulative defects vs test progress (example)"
    x-axis [W1, W2, W3, W4, W5, W6, W7, W8]
    y-axis "Cumulative defects" 0 --> 200
    line [15, 48, 92, 130, 156, 171, 178, 181]
```

## 8. Reporting

| Report | Frequency | Content | Audience |
|---|---|---|---|
| Defect summary | Daily during test phases | New, closed, open by severity; blockers | Test and dev leads |
| Quality section of status report | Weekly | Density vs targets, trend, convergence | PM, steering committee |
| Phase-end defect analysis | Each test phase end | Root-cause and phase containment analysis | Phase gate, [Lessons learned](lessons-learned.md) |
