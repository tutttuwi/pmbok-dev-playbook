# Risk Register

[English](risk-register.md) | [日本語](risk-register.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-RSK-001 |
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

## 1. Purpose

> 📝 **Guidance:** A risk is an uncertain event that, if it occurs, affects at least one project objective. Threats have negative effects; opportunities have positive effects. A problem that has already happened is an issue: move it to the [Issue log](issue-log.md). Review this register weekly and reassess all risks at every phase gate.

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

| Score | Schedule | Cost | Scope / quality |
|---|---|---|---|
| 1 | < 1 week on non-critical work | < 1% of budget | Cosmetic |
| 2 | 1-2 weeks on non-critical work | 1-3% | Minor function degraded |
| 3 | Slip of an internal milestone | 3-5% | Important function degraded, workaround exists |
| 4 | Slip of a phase gate | 5-10% | Key function unusable, no workaround |
| 5 | Slip of go-live | > 10% | Objectives of the business case not met |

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

| Type | Strategy | When to use | Example |
|---|---|---|---|
| Threat | Avoid | Change the plan to remove the threat | Drop an unproven framework in favor of the team's standard stack |
| Threat | Transfer | Shift ownership and impact to a third party | Fixed-price contract or insurance for a vendor-built module |
| Threat | Mitigate | Reduce probability or impact | Early prototype of the riskiest interface in phase 03 |
| Threat | Accept | Response not cost-effective; keep contingency | Accept minor UI rework; reserve 3 days |
| Threat | Escalate | Outside the project's authority | Company-wide network freeze affecting go-live date |
| Opportunity | Exploit | Make sure the opportunity happens | Reuse the authentication service of another product |
| Opportunity | Share | Partner with a party better able to capture it | Joint test environment with the partner vendor |
| Opportunity | Enhance | Increase probability or benefit | Automate regression tests to shorten phase 11 |
| Opportunity | Accept | Take it if it occurs, no active pursuit | Earlier hardware delivery |
| Opportunity | Escalate | Benefit lies outside the project | Platform improvement useful to other departments |

## 4. Risk Register

> 📝 **Guidance:** Write the risk as "Because of {cause}, {event} may occur, resulting in {effect}." Score both before (inherent) and after (residual) the response. Give each risk one owner and a trigger that tells you the risk is materializing.

| ID | Type | Category | Risk statement (cause / event / effect) | Phase | P | I | Score | Strategy | Response actions | Trigger | Owner | Residual P x I | Status | Last review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-001 | Threat | Requirements | Because business users have little time, requirements may be incomplete at G1, resulting in late changes and rework in 05-11 | 02 | 4 | 4 | 16 | Mitigate | Fixed weekly workshop slots; prototype key screens; BO signs off per module | Workshop attendance < 70% | BO | 2 x 4 = 8 | Open | YYYY-MM-DD |
| R-005 | Threat | External | Because the partner API sandbox depends on the partner's release, it may be unavailable at the start of 08, delaying go-live | 08 | 3 | 5 | 15 | Mitigate | Contract clause on sandbox date; build a stub for 07; weekly check with partner | Sandbox not deployed 4 weeks before 08 | PM | 2 x 4 = 8 | Open | YYYY-MM-DD |
| R-009 | Threat | Technical | Because data volume grows 3x by year 2, batch processing may exceed the night window, breaching the SLA | 09 | 3 | 4 | 12 | Mitigate | Performance test with year-2 volume; parallel batch design | Batch elapsed time > 70% of window in 09 | AR | 2 x 3 = 6 | Open | YYYY-MM-DD |
| R-012 | Opportunity | Process | Because the test team has automation skills, regression could be automated, shortening 11 by 2 weeks | 11 | 3 | 3 | 9 | Enhance | Allocate 10 pd for automation framework in 07 | Framework ready by end of 07 | Test Lead | 4 x 3 = 12 | Open | YYYY-MM-DD |

Status values: Open, Closed (risk passed), Occurred (moved to issue log as I-xxx).

## 5. Risk Categories (Prompt List)

| Category | Typical risks in software projects |
|---|---|
| Requirements | Unclear or volatile requirements, missing non-functional requirements |
| Technical | New technology, performance, integration complexity, technical debt |
| External | Vendor delivery, partner interfaces, regulation changes |
| Organizational | Key person dependency, sponsor change, competing priorities |
| Resources | Skill gaps, attrition, environment availability |
| Security | Vulnerabilities, personal data exposure, supply-chain components |
| Operations | Operability, migration, cutover, support readiness |

## 6. Risk Burndown

> 📝 **Guidance:** Track total risk exposure (sum of open risk scores) per reporting period. A healthy project shows exposure falling as uncertainty is resolved. A rising line near G4 or G5 is a warning sign.

| Week | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 |
|---|---|---|---|---|---|---|---|---|
| Total exposure | 120 | 118 | 104 | 96 | 99 | 82 | 70 | 61 |
| Open High risks | 5 | 5 | 4 | 4 | 4 | 3 | 2 | 1 |

```mermaid
xychart-beta
    title "Risk exposure burndown (example)"
    x-axis [W1, W2, W3, W4, W5, W6, W7, W8]
    y-axis "Total exposure" 0 --> 130
    bar [120, 118, 104, 96, 99, 82, 70, 61]
    line [120, 110, 100, 90, 80, 70, 60, 50]
```

The bars show actual exposure; the line shows the planned reduction.

## 7. Closed and Occurred Risks

| ID | Closed on | Outcome | Lesson (link to lessons learned) |
|---|---|---|---|
| R-003 | YYYY-MM-DD | Did not occur; prototype confirmed feasibility | LL-004 |
