# PMBOK Mapping

[English](pmbok-mapping.md) | [日本語](pmbok-mapping.ja.md)

This document explains how the playbook relates to the PMBOK® Guide. The playbook is organized by **software delivery phases**, because that is how project teams plan and contract their work. PMBOK, in contrast, describes **principles, performance domains, and focus areas** that apply across all phases. The tables below connect the two views.

> The names below are short labels used to refer to PMBOK concepts. They are not quotations. Always consult the published PMBOK® Guide for the authoritative definitions. The Japanese labels in the Japanese version are this playbook's own translations.

## 1. Editions Covered

| Edition | Structure | How this playbook uses it |
|---|---|---|
| PMBOK® Guide – Eighth Edition (2025) | 6 principles, 7 performance domains, 5 focus areas | Primary reference for every phase guide ("PMBOK Alignment" section) |
| PMBOK® Guide – Seventh Edition (2021) | 12 principles, 8 performance domains | Cross-reference in section 5 |
| PMBOK® Guide – Sixth Edition (2017) | 5 process groups, 10 knowledge areas, 49 processes | Cross-reference in section 6, because many organizations still structure their PM standards this way |

## 2. Principles (Eighth Edition)

The principles are the "why" behind the practices. The table shows where in the playbook each principle is made concrete.

| Principle | What it means in a software project | Where the playbook applies it |
|---|---|---|
| Adopt a holistic view | Optimize the whole system and its life cycle, not a single phase or team. Consider operations, users, and other systems from day one. | V-model pairing ([lifecycle](lifecycle.md)), non-functional requirements, operations design started in basic design |
| Focus on value | Every phase must keep the expected business outcome visible; scope changes are judged by value. | Business case, benefits in the charter, change request impact analysis, gate reviews |
| Embed quality into processes and deliverables | Build quality in through reviews, standards, and automation instead of inspecting it in at the end. | Review checklists in every phase, coding standards, CI, defect management, test exit criteria |
| Be an accountable leader | Decisions, owners, and accountability are explicit; leaders act on facts. | RACI in every phase, phase gate records, decision logs and ADRs |
| Integrate sustainability | Consider long-term operability, maintainability, cost of ownership, and environmental and social impact. | Operations design, maintainability review items, capacity planning, technical debt handling |
| Build an empowered culture | Teams have the information and authority to act; psychological safety enables early escalation. | Communication plan, blameless postmortems, lessons learned, tailoring by the team |

## 3. Performance Domains (Eighth Edition)

The seven performance domains are areas of practice that run in parallel throughout the project.

| Domain | Main concerns | Main templates |
|---|---|---|
| Governance | Decision rights, oversight, phase gates, compliance, project management plan | [Project management plan](../management/templates/project-management-plan.md), [phase gate review record](../management/templates/phase-gate-review-record.md), [project charter](../phases/01-concept/templates/project-charter.md) |
| Scope | Requirements, WBS, scope baseline, acceptance | [Requirements definition](../phases/02-requirements/templates/requirements-definition.md), [WBS](../management/templates/wbs.md), [RTM](../phases/02-requirements/templates/requirements-traceability-matrix.md), [change request](../management/templates/change-request.md) |
| Schedule | Activities, dependencies, milestones, critical path, progress | [Schedule](../management/templates/schedule.md), [status report](../management/templates/status-report.md) |
| Finance | Estimates, budget, cost control, benefits, earned value | [Business case](../phases/01-concept/templates/business-case.md), [status report](../management/templates/status-report.md), [closure report](../management/templates/project-closure-report.md) |
| Stakeholders | Identification, engagement, communication, expectations | [Stakeholder register](../management/templates/stakeholder-register.md), [communication plan](../management/templates/communication-plan.md), [meeting minutes](../management/templates/meeting-minutes.md) |
| Resources | Team, skills, roles, environments, vendors and procurement | [RACI matrix](../management/templates/raci-matrix.md), [environment setup](../phases/05-implementation/templates/environment-setup.md) |
| Risk | Threats and opportunities, uncertainty, issues, security risk | [Risk register](../management/templates/risk-register.md), [issue log](../management/templates/issue-log.md), [threat model](../phases/10-security-test/templates/threat-model.md) |

Quality is not a separate domain in the Eighth Edition; it is treated as a principle embedded in all domains. This playbook still keeps an explicit [quality management plan](../management/templates/quality-management-plan.md) because software projects need measurable quality targets.

## 4. Phases × Focus Areas and Domains

The five focus areas (Initiating, Planning, Executing, Monitoring and Controlling, Closing) are not phases. They repeat inside each phase: every phase is planned, executed, monitored, and closed with a review.

```mermaid
flowchart LR
    I["Initiating"] --> P["Planning"] --> E["Executing"] --> C["Closing"]
    E <--> M["Monitoring and Controlling"]
    P <--> M
    C -. "next phase / next iteration" .-> I
```

The matrix shows the emphasis of each phase. `●` = primary focus, `○` = secondary focus.

| Phase | Main focus areas | Governance | Scope | Schedule | Finance | Stakeholders | Resources | Risk |
|---|---|---|---|---|---|---|---|---|
| 01 Concept and Initiation | Initiating, Planning | ● | ● | ○ | ● | ● | ○ | ● |
| 02 Requirements | Planning, Executing | ○ | ● | ○ | ○ | ● | ○ | ● |
| 03 Basic Design | Executing | ○ | ● | ○ | ○ | ● | ○ | ● |
| 04 Detailed Design | Executing | | ○ | ○ | | | ● | ○ |
| 05 Implementation | Executing, Monitoring and Controlling | | ○ | ● | ○ | | ● | ○ |
| 06 Unit Test | Executing, Monitoring and Controlling | | ○ | ● | | | ● | ○ |
| 07 Integration Test | Executing, Monitoring and Controlling | | ○ | ● | | | ● | ● |
| 08 External Integration Test | Executing, Monitoring and Controlling | ○ | ○ | ● | | ● | ○ | ● |
| 09 Performance Test | Executing, Monitoring and Controlling | | ○ | ○ | ○ | ○ | ● | ● |
| 10 Security Test | Executing, Monitoring and Controlling | ● | ○ | ○ | | ○ | ○ | ● |
| 11 System Integration Test | Executing, Monitoring and Controlling | ● | ● | ● | | ● | ○ | ● |
| 12 Release | Executing, Closing | ● | ○ | ● | ○ | ● | ● | ● |
| 13 Operations | Closing (project), then operations | ○ | | | ● | ● | ● | ● |

## 5. Seventh Edition Cross-Reference

The Seventh Edition used 12 principles and 8 performance domains. The table maps them to the Eighth Edition labels used in this playbook. This mapping is the playbook's interpretation for orientation only.

| Seventh Edition domain | Closest Eighth Edition domains | Playbook location |
|---|---|---|
| Stakeholders | Stakeholders | Stakeholder register, communication plan |
| Team | Resources | RACI matrix, roles in each phase guide |
| Development approach and life cycle | Governance | [Lifecycle](lifecycle.md), [tailoring](tailoring.md) |
| Planning | Scope, Schedule, Finance | Project management plan, WBS, schedule |
| Project work | Resources, Governance | Development workflow, procurement in tailoring |
| Delivery | Scope (plus quality principle) | Phase deliverables, test reports, acceptance |
| Measurement | Governance, Schedule, Finance | Metrics sections, status report, quality plan |
| Uncertainty | Risk | Risk register, threat model |

## 6. Sixth Edition Cross-Reference

Organizations that use the process-based Sixth Edition can map the ten knowledge areas to the playbook as follows.

| Knowledge area | Representative processes | Playbook templates |
|---|---|---|
| Integration | Develop charter, develop PM plan, direct and manage work, perform integrated change control, close project | Project charter, project management plan, change request, phase gate review record, closure report |
| Scope | Collect requirements, define scope, create WBS, validate scope, control scope | Requirements definition, RTM, WBS, system test report (acceptance) |
| Schedule | Define and sequence activities, estimate durations, develop and control schedule | Schedule, status report |
| Cost | Estimate costs, determine budget, control costs | Business case, status report (EVM) |
| Quality | Plan, manage, and control quality | Quality management plan, review checklists, test reports, defect management guideline |
| Resource | Plan, acquire, develop, manage, and control resources | RACI matrix, environment setup |
| Communications | Plan, manage, and monitor communications | Communication plan, status report, meeting minutes |
| Risk | Identify, analyze, plan responses, implement responses, monitor risks | Risk register, threat model, issue log |
| Procurement | Plan, conduct, and control procurements | Tailoring guide (contracts), external integration test plan (third parties) |
| Stakeholder | Identify stakeholders, plan, manage, and monitor engagement | Stakeholder register, communication plan |

Process groups (Initiating, Planning, Executing, Monitoring and Controlling, Closing) map to the focus areas in section 4.

## 7. Related Frameworks

| Framework | Relationship to this playbook |
|---|---|
| IPA 共通フレーム (SLCP-JCF) | Japanese software life cycle process framework. Phase names follow common Japanese SI usage aligned with it. |
| ISO/IEC/IEEE 12207 / 15288 | Software and system life cycle processes |
| ISO/IEC/IEEE 29148 | Requirements engineering — basis of the requirements templates |
| ISO/IEC/IEEE 29119 | Software testing — basis of test plans, specifications, and reports |
| ISO/IEC 25010 | Product quality model — structure of the non-functional requirements |
| ITIL 4 / SRE | Service management and reliability practices used in operations |
| OWASP ASVS / WSTG, NIST SSDF | Secure development and security testing |

---

[← Lifecycle](lifecycle.md) | [README](../README.md) | [Review process →](review-process.md)
