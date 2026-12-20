# Lessons Learned Register

[English](lessons-learned.md) | [日本語](lessons-learned.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-LLR-001 |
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

> 📝 **Guidance:** Capture what worked and what did not while memories are fresh: at the end of every phase, after major incidents, and at closure. A lesson is only useful if it leads to a concrete change in this project or in the organization's process assets (templates, checklists, estimates). Keep sessions blameless: focus on systems and decisions, not on individuals.

## 2. Collection Process

```mermaid
flowchart LR
    A["Collect<br/>(retrospective, metrics, surveys)"] --> B["Analyze<br/>(root cause, impact)"]
    B --> C["Recommend<br/>(specific action)"]
    C --> D{"Scope of action"}
    D -->|"This project"| E["Apply in next phase<br/>(owner, due date)"]
    D -->|"Organization"| F["Submit to PMO<br/>(update templates, checklists)"]
    E --> G["Verify effect"]
    F --> G
```

Retrospective format suggestion (60-90 minutes per phase):

1. Review phase metrics (schedule, effort, defects, review findings) against plan: 10 minutes.
2. What went well / what did not / what puzzled us: individual notes, 15 minutes.
3. Group and select the top 3 topics by impact: 15 minutes.
4. Root-cause analysis (5 Whys) and actions for the top 3: 30 minutes.

## 3. Lessons Learned Register

> 📝 **Guidance:** Describe the situation factually and quantify the impact. The recommendation must be actionable ("add an interface walkthrough with the partner before G2"), not generic ("communicate better").

| ID | Date | Phase | Category | Type | Situation | Impact | Root cause | Recommendation | Action scope | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LL-001 | YYYY-MM-DD | 02 | Stakeholders | Improve | Business users attended only 55% of requirements workshops | 3-week delay of G1; 18 late requirement changes | Workshops not planned in users' business calendar | Agree fixed workshop slots with line managers at G0; track attendance weekly | Organization | PMO | Template updated |
| LL-002 | YYYY-MM-DD | 07 | Environment | Improve | Integration test environment ready 2 weeks late | Testers idle 40 pd | Environment procurement started after G2 | Start environment procurement at G1 with lead time in schedule | Organization | PMO | Open |
| LL-003 | YYYY-MM-DD | 05 | Quality | Repeat | Pull request template with security checklist | Code review findings -30%; no High vulnerabilities in phase 10 | — | Keep and share with other projects | Organization | Tech Lead | Shared |
| LL-004 | YYYY-MM-DD | 03 | Technical | Repeat | Prototype of riskiest partner interface in basic design | Risk R-003 closed early; no interface defects in 08 | — | Make prototype mandatory for new external interfaces | Organization | Architect | Proposed |

Categories: Requirements, Design, Technical, Quality, Testing, Schedule, Cost, Stakeholders, Communication, Resources, Vendor, Environment, Release, Operations.

Types: **Repeat** (practice to keep) or **Improve** (problem to prevent).

## 4. Phase Summary

| Phase | Planned vs actual effort | Planned vs actual duration | Key lesson IDs |
|---|---|---|---|
| 01 Concept | {{PD}} / {{PD}} | {{DAYS}} / {{DAYS}} | |
| 02 Requirements | | | LL-001 |
| 03 Basic Design | | | LL-004 |
| ... | | | |

## 5. Estimation Data for Future Projects

> 📝 **Guidance:** Record actual productivity so the organization can improve future estimates. Normalize by size (e.g. function points, KLOC, number of screens).

| Measure | Planned | Actual | Notes |
|---|---|---|---|
| Size | {{FP_OR_KLOC}} | | |
| Total effort (person-months) | | | |
| Productivity (e.g. KLOC per person-month) | | | |
| Effort share: requirements / design / build / test / release | | | |
| Defects per KLOC by test phase | | | |

## 6. Submission to Organizational Process Assets

| LL ID | Asset to update | Proposed change | Submitted to | Date | Decision |
|---|---|---|---|---|---|
| LL-001 | Project charter template | Add "business user availability" section | PMO | YYYY-MM-DD | Accepted |
