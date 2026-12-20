# Phase 01: Concept and Initiation

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Decide whether the organization should invest in the initiative, and if so, formally authorize a project with a clear objective, an accountable sponsor, a budget envelope, and a project manager.

This phase turns an idea or a business problem into an approved **project charter**. It deliberately stays at a coarse level: the goal is a sound go/no-go decision, not a full specification. Typical duration is 2-6 weeks depending on organizational size.

Key questions answered in this phase:

- What business problem or opportunity are we addressing, and why now?
- What outcomes (benefits) do we expect, and how will we measure them?
- Which solution options were considered, and why is the recommended one preferred?
- What is the rough cost, timeline, and risk profile?
- Who sponsors the project, who manages it, and what authority does the PM have?

## 2. PMBOK Alignment

| Aspect | Mapping |
|---|---|
| Focus area(s) | Initiating (with early Planning) |
| Performance domains (8th) | Governance, Stakeholders, Finance, Scope, Risk |
| Knowledge areas (6th) | Integration, Stakeholder, Cost, Scope, Risk |
| Principles most relevant | Focus on value; Adopt a holistic view; Be an accountable leader |

- **Governance**: the charter establishes decision rights, the sponsor's accountability, and the phase-gate structure used for the rest of the project.
- **Focus on value**: the business case links the investment to measurable benefits; these benefit metrics are revisited at every phase gate and after release.
- **Stakeholders**: identify key stakeholders early (including Ops and Security) so that later requirements do not surprise the project.
- **Finance and Risk**: use order-of-magnitude estimates with explicit ranges and contingency, and record top risks with owners from day one.

## 3. Entry Criteria

- A business problem, opportunity, or mandate (regulatory, strategic) has been raised by a requesting department or executive.
- A tentative sponsor has agreed to evaluate the initiative.
- Budget for the concept study itself (people and time) has been approved.

## 4. Inputs

| Input | Source | Notes |
|---|---|---|
| Business request / idea memo | Requesting department | Free form; may be a one-page note |
| Corporate strategy and portfolio priorities | Management / PMO | Used to check strategic alignment |
| Current-state information | Business owner, IT operations | Existing systems, pain points, KPIs |
| Enterprise architecture standards | Architecture team | Approved platforms, security policies |
| Historical data and lessons learned | PMO | Past estimates, similar projects |
| Regulatory and contractual constraints | Legal / Compliance | Data protection, industry regulations |

## 5. Activities

```mermaid
flowchart TD
    A["Receive business request"] --> B["Analyze current state and problem"]
    B --> C["Define objectives and success metrics"]
    C --> D["Identify stakeholders"]
    D --> E["Develop solution options"]
    E --> F["Rough estimate: cost, schedule, risk"]
    F --> G["Write concept proposal"]
    G --> H["Build business case"]
    H --> I{"Investment decision"}
    I -- "Rejected" --> J["Record decision and close"]
    I -- "Revise" --> E
    I -- "Approved" --> K["Draft project charter"]
    K --> L["Appoint PM and core team"]
    L --> M["Charter sign-off and kickoff"]
```

| # | Activity | Description |
|---|---|---|
| 1 | Analyze current state | Interview the business owner and users, map the as-is process at a high level, and quantify the problem (cost, time, error rate, lost revenue). |
| 2 | Define objectives | Express objectives as measurable outcomes (e.g. "reduce order processing time from 3 days to 4 hours") rather than features. |
| 3 | Identify stakeholders | Create the first version of the [stakeholder register](../../management/templates/stakeholder-register.md); include Ops, Security, Legal, and external parties. |
| 4 | Develop solution options | Consider at least three options, including "do nothing" and a buy/SaaS option where realistic. |
| 5 | Rough estimate | Produce order-of-magnitude estimates (typically -25% to +75%) by analogy or parametric methods; state assumptions. |
| 6 | Concept proposal | Summarize the problem, vision, scope boundaries, and recommended option in the [concept proposal](templates/concept-proposal.md). |
| 7 | Business case | Quantify costs, benefits, payback, NPV/ROI, and risks in the [business case](templates/business-case.md). |
| 8 | Investment decision | Present to the investment committee or sponsor; record the decision and conditions. |
| 9 | Project charter | Formalize the objective, high-level scope, milestones, budget, PM authority, and governance in the [project charter](templates/project-charter.md). |
| 10 | Kickoff | Hold the kickoff meeting; seed the [risk register](../../management/templates/risk-register.md) and [issue log](../../management/templates/issue-log.md). |

## 6. Deliverables

| Deliverable | Template | Approver |
|---|---|---|
| Concept proposal | [concept-proposal.md](templates/concept-proposal.md) | Sponsor |
| Business case | [business-case.md](templates/business-case.md) | Sponsor / investment committee |
| Project charter | [project-charter.md](templates/project-charter.md) | Sponsor |
| Stakeholder register (initial) | [stakeholder-register.md](../../management/templates/stakeholder-register.md) | PM |
| Risk register (initial) | [risk-register.md](../../management/templates/risk-register.md) | PM |
| Review checklist record | [review-checklist.md](checklists/review-checklist.md) | PMO/QA |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Ops | Security |
|---|---|---|---|---|---|---|---|
| Analyze current state | I | A | I | R | C | C | I |
| Define objectives and success metrics | A | R | C | R | I | I | I |
| Develop solution options | C | A | I | C | R | C | C |
| Rough estimate | I | A | C | I | R | C | I |
| Business case | A | R | C | R | C | I | I |
| Investment decision | A | R | C | C | I | I | I |
| Project charter | A | R | C | C | C | I | I |

> Before the PM is formally appointed, the sponsor or a designated planner typically performs the PM role.

## 8. Reviews and Quality Gate

Review the deliverables with the [concept and initiation review checklist](checklists/review-checklist.md), following the [review process](../../docs/review-process.md). The phase closes with a phase-gate review recorded in the [phase-gate review record](../../management/templates/phase-gate-review-record.md).

Exit criteria:

- [ ] The business case is approved and the investment decision is recorded with any conditions.
- [ ] The project charter is signed by the sponsor; the PM is appointed with documented authority.
- [ ] Objectives have measurable success metrics with baselines and targets.
- [ ] High-level scope, out-of-scope items, and key assumptions/constraints are explicit.
- [ ] Top risks (at least 5-10) are registered with owners.
- [ ] All `Must` items in the review checklist are `OK` or justified `N/A`.

## 9. Metrics

| Metric | Definition | Typical target |
|---|---|---|
| Benefit quantification rate | Share of expected benefits with a numeric baseline and target | 100% of primary benefits |
| Estimate range | Spread of the rough estimate (low to high) | Stated explicitly; narrows in later phases |
| Stakeholder coverage | Key stakeholder groups interviewed / identified | ≥ 90% |
| Time to decision | Days from request to investment decision | Per organizational SLA |
| Gate review defects | Open `Must` findings at the gate | 0 |

## 10. Common Pitfalls

- **Solution-first thinking**: the proposal describes a tool or feature list instead of the problem and the desired outcome.
- **Unmeasurable benefits**: "improve efficiency" without baseline numbers makes post-release benefit realization impossible to prove.
- **Single-point estimates**: committing to a fixed budget and date before requirements are known creates a false baseline.
- **Missing operational cost**: run costs (licenses, cloud, support, operations staff) are left out of the business case.
- **Invisible stakeholders**: Ops, Security, Legal, or affected external partners are involved only at release time.
- **Weak sponsorship**: the sponsor lacks budget authority or time, so decisions stall later.

## 11. Tailoring

| Context | Tailoring |
|---|---|
| Small internal tool (< 3 months) | Merge concept proposal and business case into one document; a lightweight charter (1-2 pages) is sufficient. |
| Large program / public sector | Add formal options appraisal, procurement strategy, and an independent estimate review. |
| Agile product development | Replace detailed business case with a lean canvas plus a product vision and initial roadmap; keep the charter for governance. |
| Contracted development (SI) | The client's RFP and the vendor's proposal partially replace the concept proposal; clarify contract type and acceptance criteria in the charter. |

See [tailoring guide](../../docs/tailoring.md) for general rules.

## 12. References

- PMBOK Guide 8th edition: Initiating focus area; Governance, Finance, and Stakeholders performance domains
- IPA Common Frame (SLCP-JCF): planning process
- [Lifecycle overview](../../docs/lifecycle.md)
- [PMBOK mapping](../../docs/pmbok-mapping.md)
- [Project management plan](../../management/templates/project-management-plan.md)

---

[← Previous: Lifecycle overview](../../docs/lifecycle.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next: 02 Requirements Analysis and Definition →](../02-requirements/README.md)
