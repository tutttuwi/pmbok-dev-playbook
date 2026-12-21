# Incident Postmortem: ERP Order Queue Consumer Stalled (2028-01-12)

[English](13-incident-postmortem.md) | [日本語](13-incident-postmortem.ja.md)

> Filled-in example for the fictional AOMS project. Template: [incident-postmortem.md](../../phases/13-operations/templates/incident-postmortem.md).

| Item | Value |
|---|---|
| Document ID | AOMS-OPS-PM-001 |
| Version | 1.0 |
| Status | Approved |
| Author | Yamamoto (Ops lead) |
| Reviewers | Watanabe (Architect / Tech lead), Kobayashi (QA lead), Kimura (ERP team manager, IT Division) |
| Approver | Ito (Service owner) |
| Last updated | 2028-01-17 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2028-01-14 | Yamamoto | Initial draft |
| 1.0 | 2028-01-17 | Yamamoto | Reviewed in postmortem meeting; approved |

This postmortem is blameless: it describes what the system and the process allowed to happen. The timeline uses roles, not names.

## 1. Summary

| Item | Value |
|---|---|
| Incident ID | INC-2028-0003 |
| Title | ERP order queue consumer stalled; web orders delayed in reaching the ERP |
| Severity | Sev 2 |
| Start / detected / restored | 2028-01-12 07:40 / 07:55 / 08:25 (JST) |
| Duration of user impact | 45 min (backlog fully processed at 08:41) |
| Incident commander | Takahashi (hypercare duty manager) |
| Related changes / problem record | CHG-2028-0021 (release 1.0.1) / PRB-2028-0002 |

On the second business day after go-live, the ERP rejected one order message because its delivery address was not yet registered there. The ERP integration worker kept retrying that message, and because the queue is processed in order, 210 web orders from 64 customer companies waited behind it. Customers saw their orders as accepted, but the orders reached the ERP up to 61 minutes late. The on-call engineer moved the message to the dead-letter queue and the backlog cleared by 08:41. No data was lost and no delivery was missed. [ADR-001](03-adr-001-async-erp-integration.md) had named a stalled consumer as a risk; this postmortem explains why its mitigation did not detect the incident.

## 2. Impact

| Item | Value |
|---|---|
| Users affected | 64 customer companies (210 orders); sales-admin team |
| Business impact | 210 orders registered in the ERP 16 to 61 min late; order confirmation e-mails delayed; 23 customer inquiries to sales administration; no missed cut-off, no missed delivery |
| SLO / error budget consumed | IF-001 target (orders in ERP within 5 min, 95% monthly): 210 of 6,320 January online orders late = 3.3%; January result 96.7% (met). Customer screen availability not affected |
| SLA breach | No |
| Data loss or security impact | None. All messages were retained; the held order was re-sent after the delivery address was registered |

## 3. Timeline

```mermaid
timeline
    title INC-2028-0003 (times in JST)
    section Trigger
        07.40 : ERP rejects one order message (unknown delivery address)
              : Worker retries the same message and later messages wait
    section Detection
        07.55 : Sales-admin staff report that web orders are missing in ERP
        08.02 : Queue depth alert fires (consumer lag alert silent)
        08.05 : On-call engineer acknowledges
    section Response
        08.12 : Sev 2 declared and incident commander assigned
        08.18 : Retried message identified in worker logs
    section Recovery
        08.21 : Message moved to dead-letter queue
        08.25 : Worker resumes and backlog starts draining
        08.41 : All 210 delayed orders registered in ERP
    section Closure
        09.10 : Address registered in ERP and held order re-sent
        10.30 : Incident closed at hypercare triage
```

| Time | Event | Source |
|---|---|---|
| 07:40 | ERP returned business error `E-305` (unknown delivery address) for one order; the worker started its retry cycle (exponential backoff for up to 2 hours, per ADR-001) | Worker log |
| 07:55 | Sales-admin staff called the help desk: no web orders in ERP since 07:40 | Help desk ticket |
| 08:02 | Alert MON-07 (queue depth > 100 for 10 min) fired. The consumer lag alert (> 5 min) did not fire | Monitoring |
| 08:05 | On-call engineer acknowledged | Paging tool |
| 08:12 | Sev 2 declared; incident commander assigned; sales administration informed | Incident channel |
| 08:18 | Same message ID found in 38 retry attempts | Worker log |
| 08:21 | Message moved to the dead-letter queue (queue admin guide; no runbook step) | Incident channel |
| 08:25 | Worker processing normally; backlog of 210 messages draining | Dashboard |
| 08:41 | Backlog empty; confirmation e-mails sent | Dashboard |
| 09:10 | Sales-admin staff registered the delivery address in ERP; held order re-sent | Incident channel |
| 10:30 | Incident closed after monitoring | Incident channel |

## 4. Detection and Response Analysis

| Question | Answer |
|---|---|
| How was the incident detected? Could we have detected it earlier? | First by a user report (15 min after start), then by the depth alert (22 min). The consumer lag alert required by ADR-001 was implemented as "time since the worker last polled the queue". The worker was alive and polling while it retried, so the lag stayed near 0. Measuring the age of the oldest unprocessed message, as ADR-001 intended, would have alerted at about 07:45. |
| Time to acknowledge / declare / restore vs. targets | Acknowledge 3 min (target 15 min); declare 7 min after acknowledgment; restore 20 min after acknowledgment (Sev 2 target 4 h). |
| Was the runbook useful? What was missing? | The ERP integration runbook covered worker restarts and ERP outages, but not a single message that the ERP rejects. A restart would not have helped because the same message is read first again. |
| Was communication to users and stakeholders timely? | Sales administration was informed at 08:12 and updated at 08:45. No customer notice was needed because no delivery was affected; sales admin answered the 23 inquiries with a prepared message. |

## 5. Root Cause Analysis

### 5.1 Five whys

| # | Why? | Answer |
|---|---|---|
| 1 | Why were 210 orders delayed? | The ERP integration worker did not process new messages for 45 minutes. |
| 2 | Why did it stop processing new messages? | It kept retrying one message that the ERP rejected, and the queue is processed in strict order, so later messages waited behind it. |
| 3 | Why did it retry a rejected message for so long? | The 2-hour retry window in ADR-001 was designed for ERP outages, but it was applied to every ERP error. Business errors such as `E-305` will never succeed on retry and were not distinguished. |
| 4 | Why was the message rejected? | A customer added a new delivery address in AOMS the evening before. The address is registered in the ERP only after sales-admin approval, but AOMS allowed it to be used immediately. |
| 5 | Why were these gaps not found before go-live? | External integration test verified each IF-001 error code individually with an empty queue, not the effect of a rejected message on the messages behind it. The address approval flow across AOMS and the ERP had no single owner in the requirements. |

### 5.2 Contributing factors

| Category | Factor |
|---|---|
| Technical | No error classification (transient vs. permanent); strict ordering on a single queue partition; dead-letter route used only after the full retry window |
| Process | Requirements did not define when a new delivery address may be used (FR-USR-001) |
| Detection | Consumer lag measured as time since last poll instead of age of the oldest message; depth alert slow at low traffic |
| Organizational | Cross-system flow (AOMS address → ERP approval) owned by neither the AOMS team nor the ERP team |

## 6. What Went Well / What Could Be Improved

| Went well | Could be improved |
|---|---|
| Sales-admin staff noticed within 15 minutes and used the help desk path from hypercare training | The ADR-001 lag alert did not measure what the ADR intended; a user found the issue first |
| Messages were durable; no order was lost and no duplicate was created (order number and revision in each message, ADR-001) | The runbook had no procedure for a rejected message |
| Hypercare triage and the hotfix pipeline delivered the fix (1.0.1) within 7 days | Error classification for ERP responses was not part of the interface design review |

## 7. Action Items

| ID | Action | Type | Owner | Due | Ticket | Status |
|---|---|---|---|---|---|---|
| AI-01 | Classify ERP error codes as transient or permanent; send permanent errors to the dead-letter queue after 3 attempts and notify sales administration. Update ADR-001 | Prevent | Tech lead | 2028-01-21 | AOMS-1412 | Done (release 1.0.1, 2028-01-19) |
| AI-02 | Do not allow a new delivery address in orders until the ERP confirms it; show "pending approval" to the customer | Prevent | Business owner | 2028-02-04 | AOMS-1413 | Done (release 1.0.2, 2028-02-08) |
| AI-03 | Re-implement the consumer lag alert as age of the oldest unprocessed message (> 5 min) for all queues | Detect | Ops lead | 2028-01-14 | AOMS-1414 | Done |
| AI-04 | Add runbook steps for dead-letter handling, re-send, and the sales-admin notice template | Mitigate | Ops lead | 2028-01-21 | AOMS-1415 | Done |
| AI-05 | Add "rejected message followed by normal messages" scenarios to the integration regression suite for every queue | Prevent | QA lead | 2028-01-28 | AOMS-1416 | Done |

## 8. Lessons Learned

- Classify every integration error as transient or permanent at design time, and make sure one bad message cannot block the others.
- When an ADR names a mitigation (here, the lag alert), test the mitigation itself against the failure it is meant to catch.
- Alert on how long work has been waiting, not only on how much is waiting; low-traffic hours hide depth-based problems.
- Cross-system business flows (here, address approval) need one named owner in the requirements.

## 9. Review and Approval

| Role | Name | Date |
|---|---|---|
| Incident commander | Takahashi | 2028-01-17 |
| Service owner | Ito | 2028-01-17 |
| Ops lead | Yamamoto | 2028-01-17 |
