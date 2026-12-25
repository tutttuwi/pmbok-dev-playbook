# Phase 09: Performance Test

[English](README.md) | [日本語](README.ja.md)

## 1. Purpose

Demonstrate, with measured evidence, that the system meets its performance and capacity requirements under realistic workloads, and find the bottlenecks and limits before users do.

Performance test verifies the non-functional requirements defined in [Requirements](../02-requirements/README.md) (response time, throughput, capacity, scalability, resource efficiency). It answers four questions:

1. Does the system meet its service level objectives (SLOs) at expected peak load?
2. Where is the breaking point, and how does the system fail and recover?
3. Is performance stable over time (no memory leaks, no degradation)?
4. Does capacity scale as designed when resources are added?

## 2. PMBOK Alignment

| Aspect | Alignment |
|---|---|
| Focus area(s) | Executing, Monitoring and Controlling |
| Performance domains (8th) | Scope, Finance, Resources, Risk |
| Knowledge areas (6th) | Quality, Cost, Resource, Risk |
| Principles most relevant | Embed quality into processes and deliverables; Focus on value; Integrate sustainability |

- **Quality:** Acceptance criteria are measurable SLOs agreed before testing. "Fast enough" is not a criterion.
- **Finance / Cost:** Production-like environments and load-generation tools are expensive. Plan their cost, the booking window, and what can be scaled down safely.
- **Risk:** Performance problems found late often require architecture changes. Run early smoke-level performance checks during implementation and record risks in the [risk register](../../management/templates/risk-register.md).
- **Sustainability / value:** Right-sizing based on measured capacity avoids over-provisioned infrastructure and reduces running cost and energy use.

## 3. Entry Criteria

- Performance requirements are quantified (for example, using the IPA Non-Functional Requirements Grade) and baselined.
- Functional integration tests passed for the transactions in scope; no open defects that block the scenarios.
- Performance test environment available, with configuration parity to production documented.
- Test data volume prepared at production scale (or the planned scale at the target date).
- Monitoring and APM in place on all tiers; time is synchronized across servers and load generators.
- Performance test plan and scenarios reviewed and approved.

## 4. Inputs

| Input | Source |
|---|---|
| Non-functional requirements (performance, capacity, scalability) | [Phase 02](../02-requirements/templates/non-functional-requirements.md) |
| Architecture and infrastructure design | [Phase 03](../03-basic-design/templates/basic-design-document.md) |
| Network design (bandwidth and peak demand) | [Phase 03](../03-basic-design/templates/network-design.md) |
| Physical DB design, batch job design | [Phase 04](../04-detailed-design/README.md) |
| Business volume forecasts, access logs of the current system | Business owner / Ops |
| External integration test report (environment differences) | [Phase 08](../08-external-integration-test/templates/external-integration-test-report.md) |

## 5. Activities

```mermaid
flowchart TD
    A["Confirm SLOs and acceptance criteria"] --> B["Build workload model"]
    B --> C["Design scenarios and test types"]
    C --> D["Prepare environment, data, monitoring"]
    D --> E["Script and calibrate load"]
    E --> F["Baseline run (single user, low load)"]
    F --> G["Load test at expected peak"]
    G --> H{"SLOs met?"}
    H -- "No" --> I["Bottleneck analysis and tuning"]
    I --> G
    H -- "Yes" --> J["Stress, spike, soak, scalability tests"]
    J --> K["Capacity evaluation"]
    K --> L["Performance test report"]
    L --> M["Quality gate review"]
```

1. **Confirm SLOs.** Express each requirement as a percentile with a load condition, for example "p95 of order submission ≤ 800 ms and p99 ≤ 1.5 s at 150 orders/min, error rate < 0.1%". Averages alone hide tail latency.
2. **Build the workload model.** Derive from business forecasts and production logs: user population, concurrency, transaction mix (%), think time, arrival rate, peak factor, data growth, batch windows. Prefer an open model (arrival rate) for internet-facing systems.
3. **Select the test types.**

   | Type | Question answered | Typical profile |
   |---|---|---|
   | Load | Do we meet SLOs at expected peak? | Ramp to 100% peak, hold 30-60 min |
   | Stress | Where and how do we break, and do we recover? | Step up beyond peak until failure, then step down |
   | Spike | Can we absorb sudden bursts? | Jump from normal to 3-5× in seconds |
   | Soak / endurance | Is performance stable over time? | 70-80% peak for 8-72 h |
   | Scalability | Does capacity grow with resources? | Repeat load at 1, 2, 4 nodes; compare throughput |
   | Volume / batch | Does processing fit the window at full data volume? | Production-scale data, batch run |

4. **Ensure environment parity.** Document differences from production (CPU, memory, node count, DB size, network, external simulators, cache warm-up). If the environment is smaller, agree how results are extrapolated and which risks remain.
5. **Script and calibrate.** Use realistic data variation (no single-user caching artifacts), correlation of dynamic values, and think time. Verify that load generators are not the bottleneck. Tools such as JMeter, k6, Gatling, or Locust are examples; choose what fits the protocol and the team.
6. **Monitor all tiers.** Collect client-side metrics (latency percentiles, throughput, errors) and server-side metrics (CPU, memory, GC, threads, connection pools, DB waits, I/O, network) on a common timeline.
7. **Analyze bottlenecks.** Correlate the point where latency rises with the saturated resource. Typical culprits: DB locks and slow queries, connection pool exhaustion, thread pool limits, GC pauses, N+1 calls, external API limits. Change one thing at a time and re-measure.
8. **Evaluate capacity and report.** State headroom at peak, the breaking point, recommended sizing, and residual risks.

## 6. Deliverables

| Deliverable | Template | Owner |
|---|---|---|
| Performance test plan | [performance-test-plan.md](templates/performance-test-plan.md) | Performance test lead |
| Performance test scenario | [performance-test-scenario.md](templates/performance-test-scenario.md) | Performance engineers |
| Performance test report | [performance-test-report.md](templates/performance-test-report.md) | Performance test lead |
| Tuning change log | Inside the report | Architect / Tech lead |
| Review checklist record | [review-checklist.md](checklists/review-checklist.md) | PMO / QA |

## 7. Roles and Responsibilities (RACI)

| Activity | Sponsor | PM | PMO/QA | Business Owner / User | Architect / Tech Lead | Developers | Testers | Ops |
|---|---|---|---|---|---|---|---|---|
| Confirm SLOs and acceptance criteria | I | A | C | R | R | I | C | C |
| Workload model | I | A | I | R | C | I | R | C |
| Environment and monitoring | I | A | I | I | R | C | C | R |
| Scripting and execution | I | I | I | I | C | C | R/A | C |
| Bottleneck analysis and tuning | I | I | I | I | A | R | R | R |
| Capacity evaluation and report | I | A | C | C | R | I | R | C |
| Acceptance of results | C | A | R | R | C | I | I | C |

## 8. Reviews and Quality Gate (Exit Criteria)

Reviews follow the [review process](../../docs/review-process.md) with the [review checklist](checklists/review-checklist.md).

- Every SLO met in the load test at expected peak, with results from at least two consistent runs.
- Stress test identified the breaking point and verified graceful degradation and recovery.
- Soak test showed no upward trend in memory, handles, connections, or latency.
- Batch processing fits the batch window at production data volume with the agreed margin.
- Scalability factor meets the design target where horizontal scaling is assumed.
- Environment differences and extrapolation method documented; residual risks accepted by the business owner.
- Tuning changes reflected in design documents and configuration baselines.
- Gate decision recorded in a [phase gate review record](../../management/templates/phase-gate-review-record.md).

## 9. Metrics

| Metric | Definition | Typical use |
|---|---|---|
| Response time p50 / p95 / p99 | Latency percentiles per transaction | SLO verification |
| Throughput | Transactions per second/minute at steady state | Capacity |
| Error rate | Failed requests / total requests | SLO verification, stability |
| Resource utilization | CPU, memory, I/O, network, pool usage per tier | Bottleneck and headroom |
| Headroom | Breaking-point throughput / expected peak | Capacity margin |
| Scalability factor | Throughput gain / resource gain | Architecture validation |
| Batch elapsed time | Duration vs. batch window | Operability |

## 10. Common Pitfalls

- **Testing averages.** A 300 ms average can hide a 5 s p99. Always define and report percentiles.
- **Unrealistic workload.** Same user, same data, no think time — caches make everything fast. Model the real mix and data distribution.
- **Load generator saturation.** Client CPU or network limits look like server latency. Monitor the generators too.
- **Late first run.** Running performance tests only at the end leaves no time for architecture fixes. Do an early smoke test.
- **Changing many things at once.** Tuning without one-change-per-run makes results unexplainable.
- **Ignoring external dependencies.** Simulators with zero latency hide real constraints. Model counterpart latency and rate limits.
- **No soak test.** Leaks and slow degradation appear only after hours.

## 11. Tailoring

| Context | Tailoring |
|---|---|
| Small internal system, low volume | Load test at peak and a short soak; a combined plan and scenario document. |
| Internet-facing / campaign traffic | Add spike tests, CDN and autoscaling behavior, and open-workload models. |
| Cloud with autoscaling | Test scale-out time and cost per transaction; verify limits and quotas. |
| Batch-heavy systems | Emphasize volume tests against batch windows and job dependencies. |
| Continuous delivery | Automate a performance regression suite in the pipeline with thresholds; keep full tests before major releases. |

See [tailoring](../../docs/tailoring.md).

## 12. References

- IPA Non-Functional Requirements Grade (performance and scalability items)
- ISO/IEC 25010 (performance efficiency: time behavior, resource utilization, capacity)
- ISO/IEC/IEEE 29119 (test documentation)
- SRE practice: SLO, SLI, error budget
- PMBOK Guide 8th edition — Finance, Resources, and Risk performance domains
- [Lifecycle overview](../../docs/lifecycle.md), [PMBOK mapping](../../docs/pmbok-mapping.md), [Glossary](../../docs/glossary.md)

---

[← Previous phase](../08-external-integration-test/README.md) | [Lifecycle overview](../../docs/lifecycle.md) | [Next phase →](../10-security-test/README.md)
