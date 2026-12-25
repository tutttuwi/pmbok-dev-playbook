# Phase 08: External Integration Test

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Verify that the system under development exchanges data correctly with **external systems and subsystems** — partner companies, SaaS, payment or identity providers, legacy host systems, other departments' systems — through the interfaces defined in basic design.

External integration test is the V-model counterpart of [Basic Design](../03-basic-design/README.md). It confirms that the interface specifications agreed with each counterpart are implemented on both sides, including protocol, message format, security, error handling, timeouts, retries, and idempotency.

What makes this phase different is **coordination**. The counterpart has its own schedule, environment, change process, and priorities. Most delays in this phase are caused by unprepared connections, certificates, or test data, not by code defects.

## 2. PMBOK Alignment

| Aspect | Alignment |
|---|---|
| Focus area(s) | Executing, Monitoring and Controlling |
| Performance domains (8th) | Stakeholders, Schedule, Risk, Governance |
| Knowledge areas (6th) | Quality, Stakeholder, Communications, Procurement, Schedule, Risk |
| Principles most relevant | Adopt a holistic view; Build an empowered culture; Embed quality into processes and deliverables |

- **Stakeholders / Communications:** Each counterpart is a stakeholder with its own contact, escalation path, and meeting cadence. Register them in the [stakeholder register](../../management/templates/stakeholder-register.md) and the [communication plan](../../management/templates/communication-plan.md).
- **Procurement / Governance:** Test windows, environment use, and data exchange may be bound by contracts or NDAs. Confirm what the agreement allows before connecting.
- **Schedule / Risk:** Connection slots are shared and scarce. Treat each counterpart's readiness as a dependency on the critical path and log slippage risks early.
- **Holistic view:** A defect may be in our system, the counterpart's system, or the specification itself. Resolve it jointly instead of assigning blame.

## 3. Entry Criteria

- Internal integration test exit criteria met (see [Integration Test](../07-integration-test/README.md)), or approved exceptions carried over.
- Interface specifications baselined and signed off by both parties; open points tracked in the [issue log](../../management/templates/issue-log.md).
- Connection schedule agreed with every counterpart, including contact persons and escalation paths.
- Network connectivity, firewall rules, DNS, and certificates in place and verified by a connectivity (ping-level) test.
- Test data agreed with each counterpart (IDs, accounts, master data, expected responses).
- External integration test plan and interface test specification approved.

## 4. Inputs

| Input | Source |
|---|---|
| Interface specification, basic design document | [Phase 03](../03-basic-design/templates/interface-specification.md) |
| Network design (communication flows for firewall requests and connectivity tests) | [Phase 03](../03-basic-design/templates/network-design.md) |
| API specification, batch job design (file transfer) | [Phase 04](../04-detailed-design/README.md) |
| Integration test report | [Phase 07](../07-integration-test/templates/integration-test-report.md) |
| Stakeholder register, communication plan | [Management](../../management/README.md) |
| Contracts / service agreements with counterparts | Procurement |

## 5. Activities

```mermaid
flowchart TD
    A["Identify counterparts and interfaces"] --> B["Agree connection schedule,<br/>environments and contacts"]
    B --> C["Agree test data and expected results"]
    C --> D["Write plan and interface test specification"]
    D --> E["Set up network, certificates, credentials"]
    E --> F["Connectivity test"]
    F --> G{"Connected?"}
    G -- "No" --> E
    G -- "Yes" --> H["Execute normal-flow tests"]
    H --> I["Execute error, timeout,<br/>retry and idempotency tests"]
    I --> J["Joint defect triage with counterpart"]
    J --> K{"All interfaces passed?"}
    K -- "No" --> H
    K -- "Yes" --> L["Report and joint sign-off"]
    L --> M["Quality gate review"]
```

1. **Inventory counterparts and interfaces.** For each interface: counterpart, direction, protocol (REST, SOAP, MQ, SFTP file, DB link), frequency, volume, and owner on both sides.
2. **Agree the connection schedule.** Book test windows early. Many counterparts offer only fixed slots or shared test environments. Include a dress-rehearsal slot for re-tests.
3. **Agree environments and endpoints.** Record URLs, IP ranges, ports, firewall requests, and which counterpart environment (sandbox, staging, verification) is used. Note differences from production.
4. **Prepare certificates and credentials.** Client certificates, mutual TLS, API keys, OAuth clients, and IP allow lists take lead time. Track expiry dates. Store secrets in the vault, never in documents.
5. **Agree test data.** Fix account numbers, member IDs, and master codes on both sides, and agree the expected responses, including error cases the counterpart must trigger.
6. **Check specification conformance.** Validate messages against the schema (OpenAPI, XSD, fixed-length layout), character set, line endings, field padding, numeric formats, and code tables.
7. **Test abnormal behavior.** Timeouts, retries with back-off, duplicate delivery, idempotency keys, partial file transfers, counterpart maintenance windows, and recovery after outage.
8. **Triage jointly.** Use a shared defect list with the counterpart. Agree who fixes what, and re-test in a booked slot.
9. **Report and obtain joint sign-off** for each counterpart.

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| External integration test plan | [external-integration-test-plan.md](templates/external-integration-test-plan.md) | Test lead |
| Interface test specification | [interface-test-specification.md](templates/interface-test-specification.md) | Testers |
| External integration test report | [external-integration-test-report.md](templates/external-integration-test-report.md) | Test lead |
| Shared defect and issue list | [issue-log.md](../../management/templates/issue-log.md) | Test lead / counterpart lead |
| Review checklist record | [review-checklist.md](checklists/review-checklist.md) | PMO / QA |

## 7. Roles and Responsibilities (RACI)

| Activity | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops | Security |
|---|---|---|---|---|---|---|---|---|
| Counterpart coordination and schedule | A/R | I | C | C | I | R | C | I |
| Network, certificates, credentials | I | I | I | A | R | I | R | C |
| Test data agreement | A | I | C | C | I | R | I | I |
| Plan and specification | A | C | I | C | C | R | I | C |
| Test execution | I | I | I | C | C | R/A | C | I |
| Joint defect triage | A | I | I | R | R | R | I | I |
| Report and sign-off | A | R | C | C | I | R | I | I |

> The counterpart's lead is consulted on every activity. Record the counterpart's own RACI in the plan.

## 8. Reviews and Quality Gate (Exit Criteria)

Reviews follow the [review process](../../docs/review-process.md) with the [review checklist](checklists/review-checklist.md).

- Every external interface passed normal-flow, error, timeout, and retry cases defined in the specification.
- Message conformance to the interface specification verified (schema, encoding, code values) for every message type.
- No open Critical or High defects on either side; open items have joint dispositions.
- Certificates, credentials, endpoints, and firewall settings required for production are identified, requested, and tracked with expiry dates.
- Differences between counterpart test environments and production are documented with residual risk.
- Joint sign-off obtained from each counterpart; gate decision recorded in a [phase gate review record](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Definition | Typical use |
|---|---|---|
| Interface pass rate | Interfaces fully passed / interfaces in scope | Readiness per counterpart |
| Slot utilization | Test slots used productively / slots booked | Coordination efficiency |
| Connection lead time | Days from request to working connectivity | Plan future connections |
| Defects by owner side | Ours / counterpart / specification | Specification quality, joint improvement |
| Re-test cycles | Number of re-test slots needed per interface | Schedule risk |
| Open joint issues | Count and age of shared open items | Escalation trigger |

## 10. Common Pitfalls

- **Late booking of test windows.** Counterpart slots are fixed months ahead. Book at basic design time, not at test time.
- **Certificates and allow lists forgotten.** Mutual TLS, IP allow lists, and API key issuance can take weeks. Start them with the plan.
- **"It works with the stub."** Simulators accept what the real system rejects (field lengths, code values, encodings). Test against the counterpart as early as possible.
- **Only the happy path.** Timeouts, duplicate delivery, and counterpart outages are the most common production incidents for interfaces. Agree how the counterpart will trigger error cases.
- **Unclear defect ownership.** Without a shared list and joint triage, defects bounce between teams.
- **Test environment ≠ production.** Different rate limits, data volumes, or versions on the counterpart side. Record the differences and the residual risk.

## 11. Tailoring

| Context | Tailoring |
|---|---|
| Public SaaS API with sandbox | Lightweight plan; use vendor sandbox and published test data; focus on error and rate-limit handling. |
| Many counterparts | One plan with a counterpart matrix; one report section per counterpart; staggered schedule. |
| Legacy host / file interfaces | Emphasize layout conformance, character code conversion, record counts, and control totals. |
| Contracted counterparts | Reference contract clauses for test support, environment use, and defect responsibility. |

See [tailoring](../../docs/tailoring.md).

## 12. References

- ISO/IEC/IEEE 29119 (test processes and documentation)
- IPA Common Frame (SLCP-JCF) — system integration and qualification testing processes
- OpenAPI Specification, AsyncAPI (as interface description formats)
- PMBOK Guide 8th edition — Stakeholders and Governance performance domains; 6th edition Procurement and Communications knowledge areas
- [Lifecycle overview](../../docs/lifecycle.md), [PMBOK mapping](../../docs/pmbok-mapping.md), [Glossary](../../docs/glossary.md)

---

[← Previous phase](../07-integration-test/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase →](../09-performance-test/README.md)
