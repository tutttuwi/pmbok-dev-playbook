# Definition of Done: {{PRODUCT_NAME}}

[English](definition-of-done.md) | [日本語](definition-of-done.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DOD-001 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | {{SCRUM_MASTER}} |
| Reviewers | Developers, QA Lead, Security Lead, Ops Lead |
| Approver | {{PRODUCT_OWNER}} |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Purpose and Levels

> 📝 **Guidance:** The Definition of Done (DoD) is a formal description of the quality an increment must have. Work that does not meet it is not done, is not shown as done at the sprint review, and returns to the product backlog. Use three levels so that quality is built in at the smallest possible scope and only the checks that truly need a production-like environment remain for the release.

```mermaid
flowchart LR
    S["Story DoD<br/>every backlog item"] --> I["Sprint DoD<br/>integrated increment"]
    I --> R["Release DoD<br/>release candidate"]
    R --> G{"Gate G5<br/>Go / No-Go"}
```

| Level | Applies to | Checked by | When | Evidence |
|---|---|---|---|---|
| Story | Each product backlog item | Developers (peer reviewer), Product Owner for acceptance | Before the item is marked done | Pull request, CI run, acceptance by the Product Owner |
| Sprint (increment) | All items done in the sprint, integrated | Developers, QA Lead | Before the sprint review | CI pipeline on main, test environment, [sprint review record](sprint-review-record.md) |
| Release | Release candidate for production | QA Lead, Security Lead, Ops Lead; decision by the Sponsor | Before gate G5 | Test reports, [go-live checklist](../../phases/12-release/checklists/go-live-checklist.md) |

## 2. Story-Level DoD

> 📝 **Guidance:** Every item applies to every story unless the column "Applies when" says otherwise. Items tagged in the [user story](user-story.md) (for example `security` or `ops`) add their own checks.

| ID | Criterion | Applies when | Evidence |
|---|---|---|---|
| DOD-S01 | All acceptance criteria pass, and the Product Owner has accepted the story. | Always | Story ticket |
| DOD-S02 | Code is merged to main through a pull request with at least one approval; review comments are resolved. | Always | Pull request |
| DOD-S03 | Unit tests cover new behavior; coverage of changed code meets the target (e.g. ≥ 80% line). | Always | CI report |
| DOD-S04 | Integration tests for affected APIs or components are automated and pass in CI. | Always | CI report |
| DOD-S05 | No new Critical/High findings from SAST, SCA, or secret scanning. | Always | CI security report |
| DOD-S06 | Threat model and security requirements are updated; a security-aware reviewer approved the pull request. | Tag `security` | Pull request, threat model |
| DOD-S07 | Response-time budget for affected endpoints is met in the CI performance smoke test. | Tag `perf` | CI performance report |
| DOD-S08 | Logs, metrics, alerts, and runbook entries for the feature are added. | Tag `ops` | Runbook diff, dashboard |
| DOD-S09 | Accessibility checks pass (automated scan plus keyboard check). | Tag `a11y` | Scan report |
| DOD-S10 | API specification, design notes, and the traceability matrix are updated. | Always | Repository diff |

## 3. Sprint-Level (Increment) DoD

| ID | Criterion | Evidence |
|---|---|---|
| DOD-I01 | Every story counted as done meets the story-level DoD. | Sprint backlog |
| DOD-I02 | The increment is deployed to the shared test environment from the main branch by the pipeline. | Deployment log |
| DOD-I03 | The full automated regression suite passes on the increment. | CI report |
| DOD-I04 | The performance smoke test of key scenarios stays within the agreed budget. | CI performance trend |
| DOD-I05 | No open Severity 1/2 defects on the increment; open lower-severity defects are in the product backlog. | Defect tracker |
| DOD-I06 | Dependency vulnerabilities are triaged; no unaccepted Critical/High items. | SCA dashboard |
| DOD-I07 | Release notes draft and user-facing documentation are updated for done items. | Release notes draft |
| DOD-I08 | Technical debt created in the sprint is recorded as backlog items. | Product backlog |

## 4. Release-Level DoD

> 📝 **Guidance:** These criteria correspond to the release-level test phases of the playbook. In a hybrid project they are the exit criteria of the predictive part (phases 08–12). Link the actual reports when you record the result.

| ID | Criterion | Reference | Evidence |
|---|---|---|---|
| DOD-R01 | External integration test with partner systems is complete; open defects are agreed with partners. | [Phase 08](../../phases/08-external-integration-test/README.md) | External integration test report |
| DOD-R02 | Load, stress, and endurance tests meet the NFR targets in a production-like environment. | [Phase 09](../../phases/09-performance-test/README.md) | Performance test report |
| DOD-R03 | Vulnerability assessment (and penetration test where required) shows no open Critical/High findings, or residual risks are formally accepted. | [Phase 10](../../phases/10-security-test/README.md) | Vulnerability assessment report |
| DOD-R04 | System integration test and user acceptance are complete and signed off by the business owner. | [Phase 11](../../phases/11-system-integration-test/README.md) | System test report |
| DOD-R05 | Release runbook and rollback procedure are rehearsed. | [Phase 12](../../phases/12-release/README.md) | Rehearsal record |
| DOD-R06 | Operations handover is accepted by the operations team; SLOs and monitoring are in place. | [Phase 13](../../phases/13-operations/README.md) | Operations handover |
| DOD-R07 | The [go-live checklist](../../phases/12-release/checklists/go-live-checklist.md) has no NG on Must items. | Gate G5 | Go-live checklist |

## 5. Exceptions and Change Control

> 📝 **Guidance:** The DoD may be strengthened by the team at any retrospective. Weakening it requires the Product Owner's and QA Lead's agreement and must be recorded here with the reason and an expiry date.

| Date | Criterion | Exception or change | Reason | Agreed by | Expires |
|---|---|---|---|---|---|
| YYYY-MM-DD | DOD-S07 | Performance smoke not available for batch endpoints until sprint 3 | Test harness under construction | PO, QA Lead | Sprint 3 |
