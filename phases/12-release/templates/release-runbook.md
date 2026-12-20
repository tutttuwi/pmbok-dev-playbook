# Release Runbook

[English](release-runbook.md) | [日本語](release-runbook.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REL-002 |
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

## 1. Scope and Preconditions

| Item | Value |
|---|---|
| Release ID / version | {{RELEASE_ID}} / v{{X.Y.Z}} |
| Release plan | {{PROJECT}}-REL-001 |
| Environment | Production ({{REGION}}) |
| Start time (T) | YYYY-MM-DD hh:mm (TZ) |
| Communication bridge | Chat channel / conference line |
| Rehearsal record | Rehearsal 2, YYYY-MM-DD, actual duration h:mm |

> 📝 **Guidance:** The runbook must be executable by someone who did not write it. No step may say "as usual" or "as in rehearsal". Every command is copy-pasteable, and every step has a verification and a rollback counterpart.

Preconditions (check before T):

- [ ] Go decision recorded in the release plan
- [ ] Backups completed and restore verified (backup ID: {{BACKUP_ID}})
- [ ] Operators have production access via approved privileged access procedure
- [ ] Monitoring dashboards open; alert suppression for planned outage configured

## 2. Roles

| Role | Name | Contact | Backup |
|---|---|---|---|
| Release manager (decides, keeps time) | | | |
| Operator - application | | | |
| Operator - database | | | |
| Verifier - business | | | |
| Scribe (logs actual times) | | | |

## 3. Cutover Timeline

```mermaid
gantt
    title Cutover timeline (T = 22:00)
    dateFormat HH:mm
    axisFormat %H:%M
    section Preparation
    Final check and announce start   :p1, 22:00, 15m
    Stop batch jobs and inbound I/F  :p2, after p1, 15m
    section Deployment
    Maintenance page ON              :d1, after p2, 5m
    Deploy application               :d2, after d1, 30m
    DP1 health check decision        :milestone, dp1, after d2, 0m
    section Data migration
    Delta migration                  :m1, after dp1, 90m
    Reconciliation                   :m2, after m1, 30m
    DP2 migration decision           :milestone, dp2, after m2, 0m
    section Verification
    Smoke test                       :v1, after dp2, 30m
    Business verification            :v2, after v1, 45m
    DP3 go-live decision             :milestone, dp3, after v2, 0m
    section Open
    Maintenance page OFF and restart I/F :o1, after dp3, 15m
    Announce completion              :o2, after o1, 10m
```

## 4. Cutover Steps

> 📝 **Guidance:** Use planned times from the rehearsal. The scribe records actual start/end in the last columns during execution. Rollback step IDs refer to section 6.

| Step | Planned time | Operator | Command / action | Expected result | Verification | Rollback step | Actual start | Actual end | Result |
|---|---|---|---|---|---|---|---|---|---|
| C-01 | T+0:00 | Release manager | Announce start on bridge | All roles acknowledge | Roll call complete | — | | | |
| C-02 | T+0:05 | Operator - app | `jobctl suspend --all --tag online` | All jobs in SUSPENDED state | `jobctl list` shows 0 running | RB-07 | | | |
| C-03 | T+0:15 | Operator - app | Stop inbound interfaces from partner A/B | Queues stop receiving | Queue depth constant for 5 min | RB-06 | | | |
| C-04 | T+0:30 | Operator - app | Switch load balancer to maintenance page | Users see maintenance page | `curl -I https://{{HOST}}/` returns 503 with maintenance header | RB-05 | | | |
| C-05 | T+0:35 | Operator - app | `deploy --version {{X.Y.Z}} --env prod` | Deployment succeeds | Image digest equals {{SHA256}}; health endpoint 200 | RB-04 | | | |
| C-06 | T+1:05 | Release manager | **DP1** decision | Go / rollback | Criteria in release plan section 5 | — | | | |
| C-07 | T+1:05 | Operator - DB | Run `migrate_delta.sh --cutoff {{TIMESTAMP}}` | Script ends with exit code 0 | Log shows "COMPLETED"; no ERROR lines | RB-03 | | | |
| C-08 | T+2:35 | Operator - DB | Run reconciliation SQL set R-01 to R-12 | Counts and totals match | Reconciliation report: 0 differences | RB-02 | | | |
| C-09 | T+3:05 | Release manager | **DP2** decision | Go / rollback | Release manager + business owner agree | — | | | |
| C-10 | T+3:05 | Verifier - business | Smoke test ST-01 to ST-10 | All pass | Smoke test sheet signed | RB-01 | | | |
| C-11 | T+3:35 | Verifier - business | Business verification scenarios BV-01 to BV-05 | All pass | Key user confirmation | RB-01 | | | |
| C-12 | T+4:20 | Release manager | **DP3** decision | Go-live / rollback | Sponsor approves via PM | — | | | |
| C-13 | T+4:20 | Operator - app | Maintenance page off; resume interfaces and jobs | Traffic flows normally | Error rate < 1%, p95 latency < target | — | | | |
| C-14 | T+4:35 | Release manager | Announce completion; start hypercare | Stakeholders informed | Announcement posted | — | | | |

## 5. Rollback Criteria

| Decision point | Rollback if | Rollback scope | Max rollback duration |
|---|---|---|---|
| DP1 | Deployment or health check fails and is not fixed within 15 min | RB-04 to RB-07 | 45 min |
| DP2 | Any reconciliation difference, or C-08 not complete by T+3:30 | RB-02 to RB-07 | 2 h |
| DP3 | Any critical smoke test or business scenario fails | RB-01 to RB-07 | 2 h 30 min |

> 📝 **Guidance:** Calculate the latest time to start rollback = end of window - max rollback duration. If that time is reached, the release manager must decide even if work is "almost done".

## 6. Rollback Steps

| Step | Operator | Command / action | Expected result | Verification |
|---|---|---|---|---|
| RB-01 | Release manager | Declare rollback on bridge; record reason | All roles acknowledge | Bridge log |
| RB-02 | Operator - DB | Before DP2: restore database from backup {{BACKUP_ID}}. After DP2: run `reverse_migrate.sh` | Restore completes | Row counts equal pre-cutover snapshot |
| RB-03 | Operator - DB | Discard partial delta: `migrate_delta.sh --abort` | Staging tables empty | `SELECT COUNT(*)` = 0 |
| RB-04 | Operator - app | `deploy --version {{PREVIOUS}} --env prod` | Previous version running | Image digest equals previous |
| RB-05 | Operator - app | Maintenance page off | Users reach the previous version | HTTP 200 |
| RB-06 | Operator - app | Resume inbound interfaces | Queues drain | Queue depth decreasing |
| RB-07 | Operator - app | `jobctl resume --all --tag online` | Jobs running | `jobctl list` normal |

## 7. Execution Log and Deviations

| Time | Step | Event / deviation | Decision | By |
|---|---|---|---|---|
| hh:mm | C-07 | Migration 12 min slower than rehearsal | Continue; DP2 still reachable | Release manager |

## 8. Sign-off

| Role | Name | Result | Time |
|---|---|---|---|
| Release manager | | Completed / Rolled back | |
| Business owner | | Verified | |
| Ops lead | | Accepted into hypercare | |
