# Release Runbook: AOMS 1.0.0 Cutover

[English](12-release-runbook.md) | [日本語](12-release-runbook.ja.md)

> Filled-in example for the fictional AOMS project. Template: [release-runbook.md](../../phases/12-release/templates/release-runbook.md).

| Item | Value |
|---|---|
| Document ID | AOMS-REL-002 |
| Version | 1.3 |
| Status | Approved (executed 2028-01-09) |
| Author | Yamamoto (Ops lead) |
| Reviewers | Watanabe (Architect / Tech lead), Kobayashi (QA lead), Kimura (ERP team manager, IT Division) |
| Approver | Takahashi (PM, release manager) |
| Last updated | 2028-01-09 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-11-19 | Yamamoto | Initial draft |
| 1.0 | 2027-12-03 | Yamamoto | Approved for rehearsal 1 (2027-12-04) |
| 1.1 | 2027-12-10 | Yamamoto | Rehearsal 1 actual times; 6 step corrections |
| 1.2 | 2027-12-20 | Yamamoto | Rehearsal 2 actual times; approved for cutover |
| 1.3 | 2028-01-09 | Yamamoto | Execution log and sign-off added |

## 1. Scope and Preconditions

AOMS is a new system. "Cutover" means deploying release 1.0.0 to production, loading masters from the ERP, enabling the interfaces, and opening the site to customers. Customers keep ordering by fax and e-mail until they receive their login activation e-mail, so a rollback has no customer impact.

| Item | Value |
|---|---|
| Release ID / version | AOMS-R1 / v1.0.0 |
| Release plan | AOMS-REL-001 |
| Environment | Production (cloud, Japan region) |
| Start time (T) | 2028-01-09 09:00 (JST, Sunday) |
| Communication bridge | Chat channel `#aoms-cutover` and conference line |
| Rehearsal record | Rehearsal 2, 2027-12-18, actual duration 4:40 (rehearsal 1, 2027-12-04: 5:25) |

Preconditions (check before T):

- [x] Go decision recorded in the release plan (G5, 2028-01-07)
- [x] Backups completed and restore verified (backup ID: `aoms-prod-20280109-0830`, empty schema baseline)
- [x] Operators have production access via approved privileged access procedure (valid 2028-01-09 08:00–20:00)
- [x] Monitoring dashboards open; alert suppression for planned outage configured (until 14:30)
- [x] ERP customer master update freeze in effect since 2028-01-08 18:00

## 2. Roles

| Role | Name | Contact | Backup |
|---|---|---|---|
| Release manager (decides, keeps time) | Takahashi (PM) | Bridge / mobile | Watanabe |
| Operator - application | Mirai Systems infrastructure engineer | Bridge | Mirai Systems team lead |
| Operator - database | Mirai Systems database engineer | Bridge | Watanabe |
| Operator - ERP side | ERP team on-call (IT Division) | Bridge | ERP team manager |
| Verifier - business | Ito (Business owner) with 2 key users | Bridge | Sales-admin supervisor |
| Scribe (logs actual times) | PMO member | Bridge | Kobayashi |

## 3. Cutover Timeline

```mermaid
gantt
    title AOMS cutover 2028-01-09 (T = 09.00 JST)
    dateFormat HH:mm
    axisFormat %H:%M
    section Preparation
    Final check and announce start      :p1, 09:00, 15m
    Confirm ERP freeze and suspend jobs :p2, after p1, 15m
    section Deployment
    Confirm maintenance mode            :d1, after p2, 5m
    Deploy v1.0.0                       :d2, after d1, 30m
    DP1 health check decision           :milestone, dp1, after d2, 0m
    section Master load
    Load masters from ERP               :m1, after dp1, 60m
    Reconciliation                      :m2, after m1, 30m
    DP2 load decision                   :milestone, dp2, after m2, 0m
    section Verification
    Enable interfaces and check         :i1, after dp2, 30m
    Smoke test                          :v1, after i1, 30m
    Business verification with pilots   :v2, after v1, 45m
    DP3 go-live decision                :milestone, dp3, after v2, 0m
    section Open
    Open site and resume jobs           :o1, after dp3, 15m
    Announce completion                 :o2, after o1, 10m
```

## 4. Cutover Steps

(Excerpt: commands are shown in short form; full parameters are in the operations repository.)

| Step | Planned time | Operator | Command / action | Expected result | Verification | Rollback step | Actual start | Actual end | Result |
|---|---|---|---|---|---|---|---|---|---|
| C-01 | T+0:00 | Release manager | Announce start on bridge | All roles acknowledge | Roll call complete | — | 09:00 | 09:14 | OK |
| C-02 | T+0:15 | Operator - application | Confirm ERP master freeze with ERP team; `jobctl suspend --all --tag aoms` | No ERP master changes since 01-08 18:00; all AOMS jobs SUSPENDED | ERP change log empty; `jobctl list` shows 0 running | RB-07 | 09:14 | 09:28 | OK |
| C-03 | T+0:30 | Operator - application | Confirm maintenance mode on the production URL | Customers see "coming soon" page | `curl -I https://aoms.example.com/` returns 503 with maintenance header | RB-05 | 09:28 | 09:32 | OK |
| C-04 | T+0:35 | Operator - application | `deploy --version 1.0.0 --env prod` | Deployment succeeds | Image digest equals the digest in the release record; health endpoint 200 on 3 pods | RB-05 | 09:32 | 10:02 | OK |
| C-05 | T+1:05 | Release manager | **DP1** decision | Go / rollback | Criteria in release plan section 5 | — | 10:05 | 10:05 | Go |
| C-06 | T+1:05 | Operator - database | `load_masters.sh --source erp --snapshot 2028-01-09T08:30` | Script ends with exit code 0 | Log shows "COMPLETED"; no ERROR lines | RB-04 | 10:05 | 11:15 | OK (+12 min, see §7) |
| C-07 | T+2:05 | Operator - database | Run reconciliation SQL set R-01 to R-08 against ERP extract | Counts and price totals match | Reconciliation report: 0 differences | RB-04 | 11:15 | 11:46 | OK |
| C-08 | T+2:35 | Release manager | **DP2** decision | Go / rollback | Release manager + business owner agree | — | 11:47 | 11:47 | Go |
| C-09 | T+2:35 | Operator - application | Enable IF-001, IF-002, IF-003, IF-005 production endpoints; start ERP queue consumer; connectivity checks CC-01 to CC-05 | All checks pass | CC report all green | RB-02 | 11:47 | 12:24 | OK after deviation (CC-03) |
| C-10 | T+3:05 | Verifier - business | Smoke test ST-01 to ST-10 with internal test company (orders flagged TEST) | All pass | Smoke test sheet signed | RB-03 | 12:10 | 12:48 | OK |
| C-11 | T+3:35 | Verifier - business | Business verification BV-01 to BV-05 with 3 pilot customer companies | All pass; orders visible in ERP within 5 min | Key user and pilot confirmation | RB-03 | 12:48 | 13:33 | OK |
| C-12 | T+4:20 | Release manager | **DP3** decision | Go-live / rollback | Sponsor approves via PM | — | 13:35 | 13:35 | Go-live |
| C-13 | T+4:20 | Operator - application | Maintenance mode off; enable customer login; `jobctl resume --all --tag aoms`; schedule login activation e-mails for 2028-01-10 10:00 | Site open; jobs running | Error rate < 1%; p95 < 2.0 s; activation job scheduled | RB-05, RB-06 | 13:35 | 13:52 | OK |
| C-14 | T+4:35 | Release manager | Announce completion; start hypercare | Stakeholders informed | Announcement posted | — | 13:52 | 14:00 | OK |

## 5. Rollback Criteria

Cutover window: 09:00–18:00. Latest time to start rollback: 16:30 (window end minus 1 h 30 min).

| Decision point | Rollback if | Rollback scope | Max rollback duration |
|---|---|---|---|
| DP1 | Deployment or health check fails and is not fixed within 30 min | RB-01, RB-05, RB-07 | 30 min |
| DP2 | Any reconciliation difference, or C-07 not complete by T+3:00 | RB-01, RB-04, RB-05, RB-07 | 1 h |
| DP3 | Any order flow (ST-01 to ST-04, BV-01 to BV-05) fails, or orders do not reach the ERP | RB-01 to RB-07 | 1 h 30 min |

## 6. Rollback Steps

| Step | Operator | Command / action | Expected result | Verification |
|---|---|---|---|---|
| RB-01 | Release manager | Declare rollback on bridge; record reason | All roles acknowledge | Bridge log |
| RB-02 | Operator - application | `featurectl disable integrations --env prod`; stop ERP queue consumer | No messages sent to ERP, carrier, or e-mail service | Queue consumer count 0; outbound call metrics 0 |
| RB-03 | Operator - ERP side | Cancel all TEST and pilot orders created in ERP (list from C-10 and C-11 logs) | No open AOMS-origin orders in ERP | ERP query of source = AOMS returns 0 open orders |
| RB-04 | Operator - database | `load_masters.sh --abort` (truncate loaded masters) | Master tables empty | `SELECT COUNT(*)` = 0 on all master tables |
| RB-05 | Operator - application | Keep or switch on maintenance mode; disable customer login | Customers see "coming soon" page | HTTP 503 with maintenance header |
| RB-06 | Operator - application | `mailctl cancel --campaign aoms-activate` | No activation e-mails sent | Campaign status CANCELLED |
| RB-07 | Operator - ERP side | Lift ERP customer master freeze; notify sales administration that fax and e-mail ordering continues unchanged | ERP master changes allowed | ERP team confirmation on bridge |

## 7. Execution Log and Deviations

| Time | Step | Event / deviation | Decision | By |
|---|---|---|---|---|
| 10:05 | C-05 | All 3 pods healthy; image digest verified | DP1 Go | Release manager |
| 11:15 | C-06 | Master load took 70 min, 12 min longer than rehearsal 2 (58 min): 14 customer companies added and new-year price lists updated in ERP on 2028-01-07 | Continue; DP2 still reachable before the T+3:00 limit | Release manager |
| 11:47 | C-08 | Reconciliation R-01 to R-08: 0 differences | DP2 Go | Release manager, business owner |
| 12:05 | C-09 | CC-03 (carrier API) returned HTTP 403: carrier had not yet activated allow-list #FW-311 | Carrier on-call contacted; smoke tests without IF-003 started in parallel at 12:10 | Release manager |
| 12:24 | C-09 | Carrier activated allow-list at 12:20; CC-03 passed | Continue | Operator - application |
| 13:35 | C-12 | All smoke and business verification scenarios passed; 7 pilot orders reached ERP within 3 min | DP3 Go-live (sponsor approval by phone via PM) | Release manager |
| 14:00 | C-14 | Cutover complete, 15 min later than plan; hypercare started | — | Release manager |

## 8. Sign-off

| Role | Name | Result | Time |
|---|---|---|---|
| Release manager | Takahashi | Completed | 2028-01-09 14:00 |
| Business owner | Ito | Verified | 2028-01-09 13:33 |
| Ops lead | Yamamoto | Accepted into hypercare | 2028-01-09 14:00 |
