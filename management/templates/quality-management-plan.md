# Quality Management Plan

[English](quality-management-plan.md) | [日本語](quality-management-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-QMP-001 |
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

## 1. Purpose and Scope

> 📝 **Guidance:** Describe how quality is built into the process and the deliverables, and how it is measured. Quality assurance (is the process followed?) and quality control (does the deliverable meet its criteria?) are both covered. Reference the product quality model (e.g. ISO/IEC 25010) used for non-functional requirements.

- Scope: all deliverables in the [WBS](wbs.md), phases 01-13.
- Quality model: ISO/IEC 25010 characteristics for product quality; review checklists of each phase for deliverable quality.
- Related: [Defect management guideline](defect-management-guideline.md), [Review process](../../docs/review-process.md).

## 2. Quality Objectives

> 📝 **Guidance:** Objectives must be measurable and traceable to the business case or non-functional requirements.

| ID | Objective | Measure | Target | Verified at |
|---|---|---|---|---|
| QO-01 | No severe defects in production | Critical/High defects in first 3 months after go-live | 0 Critical, <= 2 High | G6 |
| QO-02 | Requirements fully verified | Requirements with passed test cases in RTM | 100% Must, >= 95% Should | G4 |
| QO-03 | Performance meets NFR | 95th percentile response time of key transactions | <= 2.0 s at peak load | G4 |
| QO-04 | No exploitable vulnerabilities | Open Critical/High vulnerabilities (CVSS >= 7.0) | 0 | G4, G5 |
| QO-05 | Maintainable code | Static analysis high-severity findings; unit test branch coverage | 0; >= 80% | G3 |
| QO-06 | Defects found early | Share of defects found in reviews and unit tests (phases 02-06) | >= 60% of all defects | G4 |

## 3. Quality Roles

| Role | Quality responsibilities |
|---|---|
| Project Manager | Owns this plan; ensures quality activities are scheduled and funded |
| PMO / QA | Process audits, metric analysis, gate readiness checks, independent review participation |
| Architect / Tech Lead | Design and code quality, technical standards, review of designs |
| Developers | Self-checks, peer code review, unit tests |
| Testers | Test design, execution, defect reporting, test reports |
| Business Owner | Acceptance criteria, UAT, sign-off of requirements |
| Security | Security requirements, threat model, vulnerability assessment |

## 4. Review Policy

> 📝 **Guidance:** Define the review type and depth per deliverable based on risk. Formal inspections are expensive; use them for deliverables with high impact on downstream work.

| Deliverable class | Review type | Participants | Checklist | Exit condition |
|---|---|---|---|---|
| Requirements definition, NFR | Formal inspection + business walkthrough | BO, Architect, Test Lead, QA, Ops, Security | Phase 02 review checklist | All Critical/High findings closed; BO sign-off |
| Basic design, ADRs, interface specs, network design | Formal inspection | Architect, Tech Lead, Ops, Security, partner (for interfaces) | Phase 03 review checklist | Findings closed; design baseline approved |
| Detailed design | Peer review | Tech Lead, developers | Phase 04 review checklist | Findings closed |
| Source code | Pull request review (1-2 reviewers) + static analysis | Developers, Tech Lead | Coding standards | Approved PR; quality gate passed |
| Test plans and specifications | Peer review + QA sampling | Test Lead, Tech Lead, BO (for SIT) | Phase 06-11 review checklists | Findings closed |
| Release and operations documents | Walkthrough + rehearsal | Ops, Tech Lead, BO | Phase 12 checklists | Rehearsal successful |

Review metrics are recorded for each review: size (pages or KLOC), effort (person-hours), findings by severity.

## 5. Quality Metrics and Targets per Phase

> 📝 **Guidance:** The values below are **examples** often used in enterprise system development. Calibrate them with your organization's historical data. Use ranges, not single values: results far **below** the range can mean insufficient review or testing, not high quality.

| Phase | Metric | Example target range | Action when outside range |
|---|---|---|---|
| 02 Requirements | Review findings per page | 0.5-1.5 | Below: re-review sample; above: rework and re-inspect |
| 03 Basic Design | Review findings per page | 0.5-1.5 | Same as above |
| 04 Detailed Design | Review findings per page | 0.5-1.5 | Same as above |
| 05 Implementation | Code review findings per KLOC | 5-15 | Check review depth / coding skill |
| 06 Unit Test | Test cases per KLOC; defects per KLOC | 50-100; 3-8 | Analyze module-level outliers |
| 07 Integration Test | Test cases per KLOC; defects per KLOC | 15-30; 1.0-3.0 | Root-cause analysis on outlier modules |
| 08 External Integration Test | Defects per interface | 0-2 | Review interface spec with partner |
| 11 System Integration Test | Test cases per KLOC; defects per KLOC | 5-10; 0.2-0.8 | Consider additional regression or extended test |
| 13 Operations | Production defects per KLOC (first 3 months) | < 0.05 | Postmortem and preventive actions |

Additional metrics:

| Metric | Target |
|---|---|
| Unit test branch coverage | >= 80% (>= 90% for calculation logic) |
| Requirements coverage by tests (RTM) | 100% of Must requirements |
| Defect fix lead time (High) | <= 3 working days |
| Reopened defect rate | <= 5% |

## 6. Quality Assurance Activities

| Activity | Timing | Owner | Output |
|---|---|---|---|
| Process audit (are templates, reviews, and checklists used?) | Mid-phase for 02, 03, 05, 07 | PMO / QA | Audit report |
| Metric analysis | Weekly | PMO / QA | Quality section of the [Status report](status-report.md) |
| Gate readiness check | Before every gate | PMO / QA | Input to the [Phase gate review record](phase-gate-review-record.md) |
| Project health check | Monthly | PMO | [Project health checklist](../checklists/project-health-checklist.md) |

## 7. Tools and Standards

| Area | Standard / tool |
|---|---|
| Coding | Phase 05 coding standards; static analysis tool {{TOOL}} |
| Defect tracking | {{TOOL}}, rules in the [Defect management guideline](defect-management-guideline.md) |
| Test management | {{TOOL}} |
| Product quality | ISO/IEC 25010; IPA non-functional requirements grade (where applicable) |
| Testing process | ISO/IEC/IEEE 29119 (as reference) |

## 8. Continuous Improvement

- Quality metrics and root-cause analysis results are reviewed at each phase end and fed into the [Lessons learned](lessons-learned.md) register.
- Changes to this plan follow the change control process when they affect baselined targets.
