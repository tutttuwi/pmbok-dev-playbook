# Risk Register: AOMS (as of G2, 2027-06-18)

[English](pm-risk-register.md) | [日本語](pm-risk-register.ja.md)

> Filled-in example for the fictional AOMS project. Template: [risk-register.md](../../management/templates/risk-register.md).

| Item | Value |
|---|---|
| Document ID | AOMS-RSK-001 |
| Version | 1.3 |
| Status | Approved |
| Author | Takahashi (PM) |
| Reviewers | Watanabe, Kobayashi, Yamamoto, Nakamura, Ito |
| Approver | Steering committee (chair: Sato) |
| Last updated | 2027-06-18 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 1.0 | 2027-01-29 | Takahashi | Baseline at G0 (R-01 to R-05) |
| 1.1 | 2027-03-26 | Takahashi | Reassessed at G1; added R-06 to R-11 |
| 1.2 | 2027-05-07 | Takahashi | R-01 occurred (ERP spec delayed); moved to issue I-07; R-11 closed; added R-12 |
| 1.3 | 2027-06-18 | Takahashi | Reassessed at G2; added R-13 (opportunity); R-09 updated for CR-003 |

## 1. Purpose

This register records the threats and opportunities of the AOMS project (fictional). It is reviewed weekly in the project meeting and fully reassessed at each phase gate. This version is the reassessment for G2 (design baseline).

## 2. Scoring Scales

### 2.1 Probability

| Score | Level | Guideline |
|---|---|---|
| 1 | Very low | < 10% |
| 2 | Low | 10-30% |
| 3 | Medium | 30-50% |
| 4 | High | 50-70% |
| 5 | Very high | > 70% |

### 2.2 Impact

| Score | Schedule | Cost (budget JPY 180M) | Scope / quality |
|---|---|---|---|
| 1 | < 1 week on non-critical work | < JPY 1.8M | Cosmetic |
| 2 | 1-2 weeks on non-critical work | JPY 1.8–5.4M | Minor function degraded |
| 3 | Slip of an internal milestone (sprint goal) | JPY 5.4–9M | Important function degraded, workaround exists |
| 4 | Slip of a phase gate | JPY 9–18M | Key function unusable, no workaround |
| 5 | Slip of go-live (2028-01-09) | > JPY 18M | Business case objectives (BEN-01 to BEN-03) not met |

### 2.3 Probability x Impact Matrix

Score = Probability x Impact. **High (12-25)**: escalate to the steering committee and review weekly. **Medium (6-11)**: owner manages, PM reviews weekly. **Low (1-5)**: monitor at gates.

| Probability \ Impact | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **5** | 5 Low | 10 Medium | 15 High | 20 High | 25 High |
| **4** | 4 Low | 8 Medium | 12 High | 16 High | 20 High |
| **3** | 3 Low | 6 Medium | 9 Medium | 12 High | 15 High |
| **2** | 2 Low | 4 Low | 6 Medium | 8 Medium | 10 Medium |
| **1** | 1 Low | 2 Low | 3 Low | 4 Low | 5 Low |

## 3. Response Strategies

AOMS uses the standard strategies of the template: avoid, transfer, mitigate, accept, escalate for threats; exploit, share, enhance, accept, escalate for opportunities. Contingency reserve (JPY 18M) covers accepted and residual risks; use above JPY 3M per item needs steering committee approval.

## 4. Risk Register

| ID | Type | Category | Risk statement (cause / event / effect) | Phase | P | I | Score | Strategy | Response actions | Trigger | Owner | Residual P x I | Status | Last review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Threat | External | Because the ERP team has competing year-end work, the order interface spec may be late, blocking integration design and build | 03 | 5 | 4 | 20 | Mitigate | Occurred in May; see section 7 and ADR-001 (async design + ERP mock) | Spec not received by 2027-04-30 | Watanabe | - | Occurred (I-07) | 2027-06-18 |
| R-02 | Threat | Technical | Because orders concentrate at 08:00–10:00, response times may exceed p95 2.0 s / 1.0 s at peak, causing customers to return to fax | 09 | 3 | 4 | 12 | Mitigate | ADR-003 cache and autoscaling; load spike in sprint 2; two performance test rounds planned in 09 with 3 weeks between | Spike p95 > 1.5 s on any customer page | Watanabe | 2 x 4 = 8 | Open | 2027-06-18 |
| R-03 | Threat | Business | Because customers are used to fax ordering, online share may stay below 60%, so BEN-01 to BEN-03 are not realized | 13 | 3 | 5 | 15 | Mitigate | Onboarding campaign; sales visits to top 200 customers; invitation waves from 2027-12-20; usability test with 8 customers in sprint 4 | Online share < 30% one month after go-live | Ito | 2 x 5 = 10 | Open | 2027-06-18 |
| R-04 | Threat | External | Because the carrier (external company) controls its sandbox, IF-003 test environment may be unavailable or rate-limited at the start of 08, delaying G4 | 08 | 3 | 4 | 12 | Mitigate | Sandbox date in the carrier agreement (2027-09-01); carrier API stub for 05–07; monthly check with carrier | Sandbox not available 4 weeks before 08 | Takahashi | 2 x 3 = 6 | Open | 2027-06-18 |
| R-05 | Threat | Organizational | Because November is a busy month for sales admin, SMEs may not be available for system test and acceptance, delaying G4 | 11 | 2 | 3 | 6 | Mitigate | Acceptance slots booked in June; two back-up SMEs named | Booked slots cancelled twice | Ito | 2 x 2 = 4 | Open | 2027-06-18 |
| R-06 | Threat | Security | Because all customers share one database, a missing object-level authorization check may expose another company's orders, causing a data breach | 10 | 3 | 5 | 15 | Mitigate | Tenant check in repository layer; authorization test cases for every endpoint; secure code review; third-party assessment in 10 | Any authorization defect found in review or unit test | Nakamura | 2 x 4 = 8 | Open | 2027-06-18 |
| R-07 | Threat | Operations | Because the ERP customer master has duplicate and missing e-mail addresses, user invitations may fail, delaying adoption | 12 | 3 | 3 | 9 | Mitigate | Data profiling in sprint 2; cleansing by sales admin by 2027-11-30; reconciliation in two rehearsals | > 5% invalid addresses after cleansing | Ito | 2 x 3 = 6 | Open | 2027-06-18 |
| R-08 | Threat | Resources | Because two Mirai Systems engineers hold most API knowledge, their leaving may slow build | 05 | 2 | 4 | 8 | Mitigate | Pair programming; ADRs and API spec kept current; contract clause: replacement within 2 weeks | Resignation or reassignment notice | Takahashi | 2 x 3 = 6 | Open | 2027-06-18 |
| R-09 | Threat | Requirements | Because Sales wants a later cut-off, a change request during build (CR-003, submitted 2027-06-14) may add scope and push G3 | 05 | 4 | 3 | 12 | Mitigate | Cut-off already configurable (NFR-MA-03); impact analysis due 2027-07-02; decision at steering committee 2027-07-09 | CR approved with > 2 weeks impact | Takahashi | 3 x 2 = 6 | Open | 2027-06-18 |
| R-10 | Threat | Operations | Because ERP year-end closing and staff holidays fall in late December, cutover support may be thin, risking a failed go-live | 12 | 2 | 4 | 8 | Avoid | Cutover moved to Sunday 2028-01-09 after closing; ERP change freeze agreed; two rehearsals | ERP closing schedule changes | Yamamoto | 1 x 4 = 4 | Open | 2027-06-18 |
| R-12 | Threat | Technical | Because build uses an ERP mock based on draft schema v0.8, the real ERP may behave differently, causing defects late in 08 | 08 | 3 | 3 | 9 | Mitigate | Contract tests; access to ERP test system from 2027-07-20; ERP schema v1.0 diff review | Schema v1.0 differs in > 10 fields | Watanabe | 2 x 3 = 6 | Open | 2027-06-18 |
| R-13 | Opportunity | Process | Because the QA team has E2E automation skills, regression could be automated in sprints, shortening 11 by 1 week | 11 | 3 | 3 | 9 | Enhance | 10 person-days for automation in sprints 3–5; run suite nightly in CI | Suite covers UC-01 to UC-03 by sprint 5 | Kobayashi | 4 x 3 = 12 | Open | 2027-06-18 |

Status values: Open, Closed (risk passed), Occurred (moved to issue log as I-xxx).

## 5. Risk Categories (Prompt List)

| Category | Risks identified for AOMS |
|---|---|
| Requirements | R-09 (cut-off change) |
| Technical | R-02 (peak performance), R-12 (ERP mock differences) |
| External | R-01 (ERP spec), R-04 (carrier sandbox) |
| Organizational | R-05 (SME availability), R-11 (sponsor change, closed) |
| Resources | R-08 (key engineers) |
| Security | R-06 (cross-company data exposure) |
| Operations | R-07 (master data quality), R-10 (cutover timing) |
| Business | R-03 (adoption) |

## 6. Risk Burndown

Total exposure = sum of scores of open threats at month end (opportunities excluded).

| Month | 2027-01 | 2027-02 | 2027-03 | 2027-04 | 2027-05 | 2027-06 |
|---|---|---|---|---|---|---|
| Total exposure | 96 | 104 | 112 | 108 | 124 | 106 |
| Open High risks | 4 | 5 | 5 | 4 | 6 | 5 |

```mermaid
xychart-beta
    title "AOMS risk exposure (actual bars, planned line)"
    x-axis ["2027-01", "2027-02", "2027-03", "2027-04", "2027-05", "2027-06"]
    y-axis "Total exposure" 0 --> 140
    bar [96, 104, 112, 108, 124, 106]
    line [100, 96, 92, 88, 84, 80]
```

Exposure rose in May when R-01 occurred and R-12 was added; it is still above plan at G2. The steering committee asked for weekly review of the five High risks (R-02, R-03, R-04, R-06, R-09).

## 7. Closed and Occurred Risks

| ID | Closed on | Outcome | Lesson (link to lessons learned) |
|---|---|---|---|
| R-01 | 2027-05-07 | Occurred: ERP spec moved to 2027-07-16. Managed as issue I-07; ADR-001 (async + mock) kept build on schedule; contract test rework 2 person-weeks | LL-02 Fix interface spec dates in the internal agreement with dependent teams |
| R-11 | 2027-04-01 | Did not occur: sponsor confirmed in the April reorganization | - |
