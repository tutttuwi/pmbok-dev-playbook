# Stakeholder Register

[English](stakeholder-register.md) | [日本語](stakeholder-register.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-STK-001 |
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

> 📝 **Guidance:** Identify everyone who can affect or is affected by the project, understand their expectations and influence, and plan how to engage them. Start in phase 01 and review at least monthly and at every gate. This register may contain personal opinions about individuals: restrict access accordingly and write assessments in a factual, respectful way.

## 2. Stakeholder List

> 📝 **Guidance:** Power and interest use a 1 (low) to 5 (high) scale. "Key expectations" should be in the stakeholder's own terms (what success looks like to them).

| ID | Name / group | Organization / role | Project role | Power (1-5) | Interest (1-5) | Key expectations | Concerns | Phases most involved |
|---|---|---|---|---|---|---|---|---|
| S-01 | {{NAME}} | Head of Sales | Sponsor | 5 | 5 | Order lead time halved by Q4 | Budget overrun | All, gates |
| S-02 | {{NAME}} | Sales Operations Manager | Business Owner | 4 | 5 | Usable screens, minimal retraining | Losing current reports | 01, 02, 11, 12 |
| S-03 | {{NAME}} | CFO | Steering member | 5 | 2 | ROI as in business case | Hidden run costs | 01, gates |
| S-04 | Sales staff (approx. 120) | Sales department | End users | 2 | 4 | Faster order entry | Workload during cutover | 02, 11, 12 |
| S-05 | {{NAME}} | IT Operations Lead | Ops | 3 | 4 | Operable, monitored system | Night-time on-call | 03, 12, 13 |
| S-06 | {{NAME}} | Information Security Officer | Security | 4 | 3 | Compliance with security policy | Personal data handling | 02, 03, 10 |
| S-07 | {{VENDOR}} | Partner system vendor | External | 3 | 2 | Stable interface spec | Change requests late in project | 03, 08 |

## 3. Power / Interest Grid

> 📝 **Guidance:** Place each stakeholder ID in the quadrant that matches the scores above (4-5 = high). The quadrant drives the engagement approach in section 5.

```mermaid
flowchart TB
    subgraph HIGH["High power"]
        direction LR
        KS["Keep satisfied<br/>(high power, low interest)<br/>S-03 CFO"]
        MC["Manage closely<br/>(high power, high interest)<br/>S-01 Sponsor, S-02 Business Owner, S-06 Security"]
    end
    subgraph LOW["Low power"]
        direction LR
        MO["Monitor<br/>(low power, low interest)<br/>S-07 Partner vendor"]
        KI["Keep informed<br/>(low power, high interest)<br/>S-04 End users, S-05 Ops"]
    end
    HIGH ~~~ LOW
```

## 4. Engagement Assessment (Current vs Desired)

> 📝 **Guidance:** Mark the current level with **C** and the desired level with **D**. A gap between C and D needs an action in section 5. Reassess at each gate; resistance often appears in phases 02 and 12.

| ID | Unaware | Resistant | Neutral | Supportive | Leading |
|---|---|---|---|---|---|
| S-01 | | | | C | D |
| S-02 | | | C | D | |
| S-03 | | | C | D | |
| S-04 | C | | D | | |
| S-05 | | C | | D | |
| S-06 | | | C | D | |
| S-07 | | | C, D | | |

Level definitions:

| Level | Description |
|---|---|
| Unaware | Does not know about the project or its impact |
| Resistant | Aware but opposes the project or its changes |
| Neutral | Aware, neither supports nor resists |
| Supportive | Aware and supports the project and its outcomes |
| Leading | Aware and actively drives the project to success |

## 5. Engagement Actions

| ID | Gap (C to D) | Action | Channel | Owner | Due | Status |
|---|---|---|---|---|---|---|
| S-02 | Neutral to Supportive | Involve in prototype reviews of key screens during 03 | Workshop | PM | YYYY-MM-DD | Open |
| S-04 | Unaware to Neutral | Monthly newsletter and demo session before 11 | Newsletter, demo | Business Owner | YYYY-MM-DD | Open |
| S-05 | Resistant to Supportive | Agree on-call model and monitoring scope early in 03 | Meeting | Tech Lead | YYYY-MM-DD | In progress |

## 6. Review Log

| Date | Reviewed by | Changes |
|---|---|---|
| YYYY-MM-DD | PM | Initial identification in phase 01 |
