# Incident Postmortem

[English](incident-postmortem.md) | [日本語](incident-postmortem.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-OPS-PM-{{NNN}} |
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

> 📝 **Guidance:** This is a **blameless** postmortem. Describe what the system and the process allowed to happen, not who made a mistake. Use roles ("on-call engineer"), not names, in the timeline. Assume everyone acted reasonably with the information they had at the time. Draft within 3 business days and review within 5 business days of the incident.

## 1. Summary

| Item | Value |
|---|---|
| Incident ID | INC-YYYY-NNNN |
| Title | e.g. Order API returned errors after release v2.3.1 |
| Severity | Sev 1 / Sev 2 / Sev 3 |
| Start / detected / restored | YYYY-MM-DD hh:mm / hh:mm / hh:mm (TZ) |
| Duration of user impact | e.g. 50 min |
| Incident commander | |
| Related changes / problem record | CHG-NNNN / PRB-NNNN |

Two or three sentences: what happened, who was affected, how it was resolved.

## 2. Impact

| Item | Value |
|---|---|
| Users affected | e.g. About 30% of customers placing orders |
| Business impact | e.g. 1,240 failed orders; 85 call center contacts |
| SLO / error budget consumed | e.g. SL-01: 50 min, 125% of the 28-day budget |
| SLA breach | Yes / No |
| Data loss or security impact | None / describe |

## 3. Timeline

> 📝 **Guidance:** Use a single time zone. Include detection, key decisions, communications, and recovery. Mermaid timeline uses "." instead of ":" in times.

```mermaid
timeline
    title INC-YYYY-NNNN (times in JST)
    section Trigger
        09.58 : Release v2.3.1 deployed
    section Detection
        10.02 : Error rate alert fired
        10.05 : On-call engineer acknowledged
    section Response
        10.15 : Sev 1 declared and status page updated
        10.30 : Release identified as likely cause
    section Recovery
        10.40 : Rollback to v2.3.0 started
        10.52 : Error rate back to normal
    section Closure
        11.30 : Incident closed after monitoring
```

| Time | Event | Source |
|---|---|---|
| 09:58 | Release v2.3.1 deployed by pipeline | Deploy log |
| 10:02 | Alert MON-02 (5xx > 1%) fired | Monitoring |
| 10:15 | Sev 1 declared; incident commander assigned | Incident channel |
| 10:40 | Decision to roll back | Incident channel |
| 10:52 | Service restored; error rate < 0.1% | Dashboard |

## 4. Detection and Response Analysis

| Question | Answer |
|---|---|
| How was the incident detected? Could we have detected it earlier? | |
| Time to acknowledge / declare / restore vs. targets | |
| Was the runbook useful? What was missing? | |
| Was communication to users and stakeholders timely? | |

## 5. Root Cause Analysis

### 5.1 Five whys

| # | Why? | Answer |
|---|---|---|
| 1 | Why did orders fail? | The order API threw a null pointer error for orders with coupons. |
| 2 | Why did the error occur? | A new field was not populated for coupon orders created before the release. |
| 3 | Why was this not found in testing? | Test data contained only orders created by the new version. |
| 4 | Why did test data not include legacy records? | The test data guideline has no rule for pre-existing data. |
| 5 | Why does the guideline lack it? | Migration-related test cases are owned by no team. |

> 📝 **Guidance:** Stop when you reach a cause the organization can change (process, design, tooling). There may be several branches; add tables as needed.

### 5.2 Contributing factors

| Category | Factor |
|---|---|
| Technical | No null check; no canary stage for this service |
| Process | Test data guideline gap |
| Detection | Alert fired 4 min after deploy; acceptable |
| Organizational | |

## 6. What Went Well / What Could Be Improved

| Went well | Could be improved |
|---|---|
| Alert fired within 4 minutes | Rollback decision took 25 minutes |
| Rollback procedure worked as rehearsed | Status page updated late |

## 7. Action Items

| ID | Action | Type | Owner | Due | Ticket | Status |
|---|---|---|---|---|---|---|
| AI-01 | Add canary stage (5% traffic, 15 min) to order API pipeline | Prevent | Tech Lead | YYYY-MM-DD | | Open |
| AI-02 | Add legacy-data cases to test data guideline | Prevent | QA lead | | | Open |
| AI-03 | Define rollback decision criteria in deployment runbook (max 10 min) | Mitigate | Ops lead | | | Open |
| AI-04 | Automate status page update from Sev 1 declaration | Detect / communicate | Ops | | | Open |

> 📝 **Guidance:** Each action is specific, has one owner and a due date, and is tracked in the normal backlog. Classify as Prevent, Detect, or Mitigate. Review completion in the monthly operations report.

## 8. Lessons Learned

- Key learning that applies beyond this incident (feed into the lessons learned register).

## 9. Review and Approval

| Role | Name | Date |
|---|---|---|
| Incident commander | | |
| Service owner | | |
| Ops lead | | |
