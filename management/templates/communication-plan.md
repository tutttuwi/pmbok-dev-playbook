# Communication Plan

[English](communication-plan.md) | [日本語](communication-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-COM-001 |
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

> 📝 **Guidance:** Define who needs which information, when, in what format, and through which channel. Base the audience on the [Stakeholder register](stakeholder-register.md). The goal is the right information at the right time, not maximum information.

## 2. Communication Principles

- One source of truth: status, risks, issues, and decisions live in the project repository / tool at {{LOCATION}}; e-mails and chat link to it.
- Bad news travels fast: a Red status or a new risk with score >= 12 is reported to the sponsor within one working day, not at the next meeting.
- Decisions are recorded: every decision made in a meeting appears in the [meeting minutes](meeting-minutes.md) with an owner.
- Language and time zones: {{LANGUAGES}}; core hours {{CORE_HOURS}} ({{TIME_ZONE}}).

## 3. Meetings

> 📝 **Guidance:** Keep the number of standing meetings small. Each meeting must have a purpose, a decision scope, and an output.

| Meeting | Purpose | Chair | Participants | Frequency / timing | Inputs | Outputs |
|---|---|---|---|---|---|---|
| Steering committee | Strategic decisions, gate approvals, escalations | Sponsor | Sponsor, Business Owner, IT Head, PM, PMO | Monthly and at gates | Status report, gate package | Decisions, gate record |
| Change control board | Decide change requests | PM | PM, Business Owner, Tech Lead, PMO | Weekly (Tue) | Change requests | CR decisions |
| Project status meeting | Progress, risks, issues | PM | Team leads, PMO | Weekly (Mon) | Status data | Status report, actions |
| Daily stand-up | Coordinate daily work, surface blockers | Team lead | Team | Daily, 15 min | Task board | Blockers to issue log |
| Requirements / design review | Review deliverables | Author's lead | Reviewers per phase guide | Per deliverable | Draft deliverable, checklist | Review record |
| Vendor coordination | Interface and delivery alignment | PM | PM, vendor PM | Bi-weekly | Interface issues | Actions |

## 4. Reports and Information Distribution

| Information | Audience | Format / template | Frequency | Channel | Owner |
|---|---|---|---|---|---|
| Project status | Steering committee, team leads | [Status report](status-report.md) | Weekly | Repository + e-mail link | PM |
| Executive summary | Sponsor, CFO | One-page summary | Monthly | Steering meeting | PM |
| Risk and issue status | PM, team leads | [Risk register](risk-register.md), [Issue log](issue-log.md) | Weekly | Repository | PM |
| Gate decision | All stakeholders | [Phase gate review record](phase-gate-review-record.md) | Per gate | E-mail announcement | PM |
| Release information | End users, help desk | Release notes | Per release | Portal, e-mail | Business Owner |
| Project news | End users | Newsletter | Monthly | Intranet | Business Owner |
| Incident communication | Business Owner, help desk | Incident notice | On event | Chat, e-mail | Ops |

## 5. Escalation Path

> 📝 **Guidance:** Define response times so that people know when to escalate further.

```mermaid
flowchart LR
    T["Team member"] -->|"not resolved in 1 day"| L["Team lead"]
    L -->|"not resolved in 2 days"| P["Project manager"]
    P -->|"exceeds PM authority or 5 days"| S["Sponsor / Steering committee"]
```

| Level | Escalate to | Expected response |
|---|---|---|
| 1 | Team lead | Same day |
| 2 | Project manager | 1 working day |
| 3 | Sponsor / steering committee | 3 working days, or emergency meeting |

## 6. Contact List

| Role | Name | E-mail / chat handle | Deputy |
|---|---|---|---|
| Sponsor | {{NAME}} | {{CONTACT}} | {{NAME}} |
| Project manager | {{NAME}} | {{CONTACT}} | {{NAME}} |
| Business Owner | {{NAME}} | {{CONTACT}} | {{NAME}} |
| Tech Lead | {{NAME}} | {{CONTACT}} | {{NAME}} |

## 7. Document and Communication Tools

| Purpose | Tool / location | Access |
|---|---|---|
| Documents and templates | {{REPOSITORY_URL}} | Project members |
| Task and defect tracking | {{TOOL}} | Project members, vendor |
| Chat | {{TOOL}} channel #{{CHANNEL}} | Project members |
| Confidential material | {{SECURE_LOCATION}} | Named individuals only |

## 8. Plan Review

This plan is reviewed at every phase gate and whenever the stakeholder register changes significantly.
