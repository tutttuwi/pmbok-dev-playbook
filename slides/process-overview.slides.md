---
marp: true
theme: default
paginate: true
header: "PMBOK Dev Playbook — Process Overview"
footer: "[English](process-overview.slides.md) | [日本語](process-overview.slides.ja.md)"
style: |
  section { font-size: 26px; }
  table { font-size: 20px; }
  h1 { color: #1f3b73; }
  section.lead h1 { font-size: 56px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# PMBOK Dev Playbook

How we run software delivery projects: phases, templates, and reviews

{{PRESENTER}} / {{DATE}}

---

# Why a Common Process?

- Everyone knows **what to produce** and **when it is good enough**
- Reviews find defects early, when they are cheap to fix
- Phase gates turn opinions into **evidence-based decisions**
- Templates and checklists capture lessons from past projects
- Text-only (Markdown / Mermaid / Marp): diffable, reviewable, versioned with code

---

# Basis: PMBOK® Guide

| Concept | Eighth Edition | How we use it |
|---|---|---|
| Principles | 6 | Why we work this way |
| Performance domains | 7: Governance, Scope, Schedule, Finance, Stakeholders, Resources, Risk | Cross-phase management templates |
| Focus areas | 5: Initiating → Closing | Repeated inside every phase |

Phases follow Japanese SI / V-model practice. See `docs/pmbok-mapping.md`.

---

# 13 Phases

| Define | Build | Verify | Transition / Run |
|---|---|---|---|
| 01 Concept | 05 Implementation | 07 Integration Test | 12 Release |
| 02 Requirements | 06 Unit Test | 08 External Integration Test | 13 Operations |
| 03 Basic Design | | 09 Performance Test | |
| 04 Detailed Design | | 10 Security Test | |
| | | 11 System Integration Test | |

---

# V-Model: Design Defines the Test

| Left side | ⟷ | Right side |
|---|---|---|
| 02 Requirements | ⟷ | 11 System Integration Test |
| 02 Non-functional requirements | ⟷ | 09 Performance / 10 Security |
| 03 Basic Design | ⟷ | 08 External Integration Test |
| 04 Detailed Design | ⟷ | 07 Integration Test |
| 05 Implementation | ⟷ | 06 Unit Test |

Start test planning as soon as the paired design is baselined.

---

# What Each Phase Provides

```text
phases/NN-<phase>/
├── README.md          ← how to proceed: entry/exit criteria, activities, RACI, metrics
├── templates/         ← deliverable templates
└── checklists/        ← review perspectives with IDs (e.g. REQ-01)
```

Every file exists in English (`x.md`) and Japanese (`x.ja.md`).

---

# Phase Gates

| Gate | Decision |
|---|---|
| G0 | Start the project (business case, charter) |
| G1 | Baseline requirements and estimate |
| G2 | Baseline design; start build |
| G3 | Code complete; start integration |
| G4 | Quality is sufficient for release |
| G5 | Go / No-Go for production |
| G6 | Close the project; operations accepts |

Outcomes: **Go / Conditional go / Hold / Stop**

---

# How Reviews Work

1. Author self-checks with the phase checklist
2. Materials sent ≥ 2 business days before
3. Reviewers prepare individually, by perspective
4. Meeting confirms and classifies findings (Critical / Major / Minor)
5. Author fixes; moderator verifies
6. Record result and metrics; baseline the deliverable

---

# Tailoring

- Choose the life cycle: predictive, hybrid, or adaptive
- Merge or drop deliverables by size and risk — and record why
- Never drop: scope and acceptance criteria, risk management, security testing, rollback plan, operations owner

See `docs/tailoring.md`.

---

# Getting Started

1. Read `docs/lifecycle.md` and `docs/tailoring.md`
2. Write the tailoring decisions in the project management plan
3. Copy the templates you need into your repository
4. Review with checklists; decide at gates
5. Feed lessons learned back via pull requests

---

<!-- _class: lead -->

# Questions?
