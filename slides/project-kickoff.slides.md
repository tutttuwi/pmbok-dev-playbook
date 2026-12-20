---
marp: true
theme: default
paginate: true
header: "{{PROJECT_NAME}} — Project Kickoff"
footer: "{{ORGANIZATION}} | {{DATE}} | Confidentiality: {{CLASSIFICATION}}"
style: |
  section { font-size: 26px; }
  table { font-size: 20px; }
  h1 { color: #1f3b73; }
  section.lead h1 { font-size: 56px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# {{PROJECT_NAME}}

Project Kickoff

{{PM_NAME}}, Project Manager / {{DATE}}

<!-- Guidance: Template for the kickoff meeting. Replace every {{...}} placeholder and delete these comments. Source the content from the project charter and the project management plan. -->

---

# Agenda

1. Background and objectives
2. Scope
3. Approach and schedule
4. Organization and roles
5. Ways of working
6. Risks and assumptions
7. Next steps
8. Q&A

---

# Background and Objectives

**Why this project**

- {{Business problem or opportunity, one line}}
- {{Current pain point with a number, e.g. "Order entry takes 12 minutes per order"}}

**Objectives (measurable)**

| Objective | Measure | Target | By when |
|---|---|---|---|
| {{Reduce order processing time}} | {{Average minutes per order}} | {{≤ 3 min}} | {{YYYY-MM}} |

---

# Scope

| In scope | Out of scope |
|---|---|
| {{Order management web application}} | {{Mobile app}} |
| {{Interface with ERP}} | {{Data warehouse changes}} |
| {{Migration of open orders}} | {{Historical data older than 5 years}} |

Key deliverables: {{requirements definition, system, operations handover, ...}}

---

# Approach

- Life cycle: {{Hybrid — requirements and basic design predictive; build in 2-week sprints; tests and release predictive}}
- Process: PMBOK Dev Playbook, tailored as recorded in the project management plan
- Tailoring highlights:
  - {{e.g. Unit test specification replaced by test code + coverage report}}
  - {{e.g. External integration test merged into system integration test}}

---

# Milestones and Phase Gates

| Milestone | Target date | Gate |
|---|---|---|
| Project approved | {{YYYY-MM-DD}} | G0 |
| Requirements baseline | {{YYYY-MM-DD}} | G1 |
| Design baseline | {{YYYY-MM-DD}} | G2 |
| Build complete | {{YYYY-MM-DD}} | G3 |
| Test complete | {{YYYY-MM-DD}} | G4 |
| Go-live | {{YYYY-MM-DD}} | G5 |
| Project closure | {{YYYY-MM-DD}} | G6 |

---

# Organization

| Role | Name | Responsibility |
|---|---|---|
| Sponsor | {{name}} | Owns the business case; final decisions at gates |
| Project manager | {{name}} | Plans and controls the project |
| Business owner | {{name}} | Requirements decisions and acceptance |
| Architect / tech lead | {{name}} | Architecture and technical quality |
| QA / PMO | {{name}} | Quality assurance, reviews, metrics |
| Operations lead | {{name}} | Operability and handover |

Escalation path: Team → PM → Steering committee ({{frequency}})

---

# Ways of Working

| Meeting | Frequency | Participants | Output |
|---|---|---|---|
| Daily stand-up | Daily, 15 min | Team | Blockers |
| Progress meeting | Weekly | PM, leads | Status report |
| Steering committee | Monthly | Sponsor, PM, owners | Decisions |
| Phase gate review | End of phase | Sponsor, PM, QA | Gate record |

Tools: {{repository}}, {{issue tracker}}, {{chat}}. Documents live in `{{docs path}}` as Markdown.

---

# Top Risks and Assumptions

| ID | Risk | P | I | Response | Owner |
|---|---|---|---|---|---|
| R-01 | {{ERP interface spec arrives late}} | {{H}} | {{H}} | {{Agree spec deadline; mock the interface}} | {{name}} |
| R-02 | {{Key users not available for requirements}} | {{M}} | {{H}} | {{Book workshops now; sponsor commitment}} | {{name}} |

Assumptions: {{e.g. production infrastructure is provided by the platform team by YYYY-MM}}

---

# Next Steps

| Action | Owner | Due |
|---|---|---|
| {{Confirm stakeholder register}} | {{PM}} | {{YYYY-MM-DD}} |
| {{Schedule requirements workshops}} | {{Business analyst}} | {{YYYY-MM-DD}} |
| {{Set up repository and CI}} | {{Tech lead}} | {{YYYY-MM-DD}} |

---

<!-- _class: lead -->

# Q&A

Contact: {{PM_NAME}} — {{contact channel}}
