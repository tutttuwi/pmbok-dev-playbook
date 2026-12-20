# Batch Job Design: {{JOB_NET_NAME}}

[English](batch-job-design.md) | [日本語](batch-job-design.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DD-004 |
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

## 1. Overview

> 📝 **Guidance:** One document per job net (a group of jobs that run together under one schedule). Describe the business purpose first, then the technical flow. Operators must be able to understand restart procedures from this document alone.

| Item | Value |
|---|---|
| Job net ID | JN-SHIP-01 |
| Job net name | Daily shipping instruction |
| Business purpose | Send confirmed orders to the warehouse and update order status |
| Requirement IDs | FR-040, NFR-OPS-005 |
| Scheduler | {{SCHEDULER}} (for example cron, a job management product, or a cloud workflow service) |
| Owner | {{TEAM}} |

## 2. Job Flow

```mermaid
flowchart TD
    S(["Start 01:00 JST"]) --> J1["J01 Check preconditions<br/>(previous day closed)"]
    J1 -->|"OK"| J2["J02 Extract confirmed orders"]
    J1 -->|"NG"| X1["Alert and stop"]
    J2 --> J3["J03 Create shipping file"]
    J3 --> J4["J04 Transfer file to warehouse<br/>(SFTP)"]
    J4 --> J5["J05 Update order status<br/>to SHIPPING_REQUESTED"]
    J5 --> J6["J06 Send completion report"]
    J6 --> E(["Finish"])
    J4 -->|"Transfer failed"| R1["Retry 3 times<br/>every 5 min"]
    R1 -->|"Still failed"| X2["Alert to operations"]
```

## 3. Job List

| Job ID | Name | Program | Input | Output | Commit unit | Expected time |
|---|---|---|---|---|---|---|
| J01 | Check preconditions | `ship-precheck` | Day-closing flag | Return code | — | 1 min |
| J02 | Extract confirmed orders | `ship-extract` | `orders` (status = CONFIRMED) | `batch.ship_work` | 5,000 rows | 10 min |
| J03 | Create shipping file | `ship-file` | `batch.ship_work` | `SHIP_YYYYMMDD.csv` | File | 5 min |
| J04 | Transfer file | `ship-transfer` | Shipping file | Remote file + checksum | File | 2 min |
| J05 | Update status | `ship-update` | `batch.ship_work` | `orders.status` | 1,000 rows | 10 min |
| J06 | Completion report | `ship-report` | Job results | Email / chat notification | — | 1 min |

## 4. Scheduling

| Item | Value |
|---|---|
| Frequency | Daily, including holidays |
| Start time | 01:00 JST |
| Must finish by (deadline) | 04:00 JST (warehouse import at 05:00) |
| Calendar | Business calendar `CAL-STD`; skip on system maintenance days |
| Predecessor jobs | JN-CLOSE-01 (day closing) completed normally |
| Successor jobs | JN-INV-02 (inventory sync) |
| Concurrency | Must not run concurrently with itself; exclusive lock on `batch.ship_work` |
| Online impact | Online service available; J05 uses small commits to avoid lock contention |

## 5. Return Codes and Notifications

| Return code | Meaning | Scheduler action | Notification |
|---|---|---|---|
| 0 | Normal end | Continue | None |
| 4 | Warning (for example zero target rows) | Continue | Chat channel |
| 8 | Business error (data issue) | Stop job net | Ops on-call + business owner |
| 12 | System error | Stop job net | Ops on-call (page) |

## 6. Restart and Rerun Design

> 📝 **Guidance:** Define, for every job, whether it can be rerun from the start, restarted from a checkpoint, or must be skipped. Write the operator procedure, not just the principle.

| Job ID | Restart method | Precondition for rerun | Operator procedure |
|---|---|---|---|
| J01 | Rerun from start | None | Rerun the job |
| J02 | Rerun from start | Work table truncated automatically at start | Rerun the job |
| J03 | Rerun from start | Existing file overwritten | Rerun the job |
| J04 | Rerun from start | Remote side accepts overwrite of the same file name | Rerun; verify checksum in log |
| J05 | Restart from checkpoint | Processed rows flagged in work table | Rerun; only unflagged rows are processed |
| J06 | Rerun or skip | None | Skip if J05 completed and report was sent manually |

## 7. Idempotency

- Each job produces the same result when run twice with the same input. Achieve this with: truncate-and-load work tables, overwrite of output files, and status updates guarded by the current status (`UPDATE ... WHERE status = 'CONFIRMED'`).
- Use a business date parameter (`--business-date=YYYY-MM-DD`) instead of the system clock so that reruns on a later day process the correct data.
- External transfers include a file name with the business date and a checksum file so the receiver can detect duplicates.

## 8. Error Handling and Data Recovery

| Scenario | Detection | Recovery |
|---|---|---|
| Invalid record in source data | Validation in J02 | Skip and write to error table; job ends with RC 4; business owner corrects data |
| Database unavailable | Connection error | RC 12; rerun after recovery |
| Partial update in J05 | Checkpoint flags | Restart from checkpoint |

## 9. Performance and Capacity

| Item | Value |
|---|---|
| Normal volume | 10,000 orders/day |
| Peak volume | 60,000 orders/day (sale season) |
| Required throughput | 60,000 rows within 30 minutes for J02-J05 |
| Resource limits | Maximum 4 parallel threads; DB connection pool 8 |

## 10. Logging and Monitoring

- Log start, end, input count, output count, error count, and elapsed time for each job.
- Counts must reconcile: input = output + skipped + error.
- Monitor the deadline: alert if the job net has not finished by 03:30 JST.

## 11. Test Considerations

- Zero-row input, peak-volume input, invalid records, and rerun after failure at each job.
- Business date across month end and year end.

## 12. Open Issues

| No. | Issue | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Confirm whether the warehouse can accept a resent file | PM | YYYY-MM-DD | Open |
