---
marp: true
theme: default
paginate: true
header: "{{PROJECT_NAME}} — Phase Gate Review {{GATE_ID}}"
footer: "{{ORGANIZATION}} | {{DATE}} | Confidentiality: {{CLASSIFICATION}}"
style: |
  section { font-size: 26px; }
  table { font-size: 20px; }
  h1 { color: #1f3b73; }
  section.lead h1 { font-size: 52px; }
  .green { color: #1a7f37; font-weight: bold; }
  .amber { color: #b26b00; font-weight: bold; }
  .red { color: #c62828; font-weight: bold; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Phase Gate Review {{GATE_ID}}

{{PROJECT_NAME}} — end of {{PHASE_NAME}}

{{PM_NAME}} / {{DATE}}

<!-- Guidance: Use with management/checklists/phase-gate-checklist.md. Record the decision in management/templates/phase-gate-review-record.md. Keep the deck under 12 slides; details go to the appendix. -->

---

# Decision Requested

> **Proposal: {{Go / Conditional go / Hold / Stop}}** to proceed to {{NEXT_PHASE}}

- Conditions (if conditional): {{condition, owner, due date}}
- Decision makers: {{Sponsor}}, {{Steering committee members}}

---

# Overall Status

| Area | Status | Comment |
|---|---|---|
| Scope | <span class="green">G</span> | {{Requirements baseline approved; 3 change requests approved}} |
| Schedule | <span class="amber">A</span> | {{SPI 0.94; design finished 1 week late; recovered by parallel review}} |
| Cost | <span class="green">G</span> | {{CPI 1.02}} |
| Quality | <span class="green">G</span> | {{All Critical/Major review findings closed}} |
| Risk | <span class="amber">A</span> | {{R-01 ERP spec delay still open}} |
| Stakeholders | <span class="green">G</span> | {{Business owner signed off}} |

G = on track, A = at risk with a plan, R = off track, needs a decision

---

# Phase Objectives vs Results

| Objective of {{PHASE_NAME}} | Result | Evidence |
|---|---|---|
| {{All functional requirements defined and approved}} | {{Achieved}} | {{Requirements definition v1.0}} |
| {{NFRs quantified}} | {{Achieved}} | {{NFR v1.0, 42 items}} |
| {{Traceability established}} | {{Partially — 3 items TBD}} | {{RTM v1.0}} |

---

# Deliverables and Reviews

| Deliverable | Version | Review type | Findings (C/M/m) | Open |
|---|---|---|---|---|
| {{Requirements definition}} | {{1.0}} | {{Inspection}} | {{0 / 12 / 35}} | {{0}} |
| {{Non-functional requirements}} | {{1.0}} | {{Technical review}} | {{1 / 5 / 10}} | {{0}} |

C = Critical, M = Major, m = Minor

---

# Exit Criteria

| ID | Criterion | Result |
|---|---|---|
| {{PM-01}} | {{All planned deliverables approved}} | {{OK}} |
| {{PM-05}} | {{No open Critical/Major findings}} | {{OK}} |
| {{PM-09}} | {{Plan for next phase updated and resourced}} | {{OK}} |
| {{REQ-xx}} | {{Phase-specific criterion}} | {{NG → condition C-1}} |

---

# Key Metrics

| Metric | Target | Actual | Comment |
|---|---|---|---|
| {{Review finding density}} | {{0.5–1.5 / page}} | {{0.9 / page}} | {{Within range}} |
| {{Requirements volatility}} | {{≤ 10%}} | {{6%}} | |
| {{Effort variance}} | {{± 10%}} | {{+4%}} | |

---

# Top Risks and Issues

| ID | Description | Status | Response | Owner | Due |
|---|---|---|---|---|---|
| {{R-01}} | {{ERP interface spec delay}} | {{Open}} | {{Mock interface; spec deadline YYYY-MM-DD}} | {{name}} | {{YYYY-MM-DD}} |
| {{I-07}} | {{Test environment procurement}} | {{In progress}} | {{Escalated to infrastructure manager}} | {{name}} | {{YYYY-MM-DD}} |

---

# Plan for the Next Phase

- Scope: {{what the next phase will deliver}}
- Milestones: {{dates}}
- Resources: {{team size, key roles secured / not secured}}
- Budget for the next phase: {{amount}}
- Key changes from the original plan: {{e.g. external integration test moved 2 weeks later}}

---

# Decision

| Item | Content |
|---|---|
| Decision | {{Go / Conditional go / Hold / Stop}} |
| Conditions | {{C-1: Resolve 3 TBD requirements by YYYY-MM-DD (owner)}} |
| Approved by | {{name, role}} |
| Date | {{YYYY-MM-DD}} |

---

<!-- _class: lead -->

# Appendix

{{Detailed metrics, review logs, change request list}}
