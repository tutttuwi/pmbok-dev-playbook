# Performance Test Review Checklist

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist to review the performance test plan, the performance test scenario, and the performance test report. Record `OK`, `NG`, or `N/A` for every item and explain every `NG` and `N/A`.

## 1. Acceptance Criteria (SLOs)

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PT-01 | Every acceptance criterion traces to a non-functional requirement ID. | Must | | |
| PT-02 | Response time criteria use percentiles (p95 / p99), not averages only. | Must | | |
| PT-03 | Each criterion states the load condition (arrival rate or concurrency) under which it applies. | Must | | |
| PT-04 | Throughput, error rate, and resource utilization limits are defined. | Must | | |
| PT-05 | Batch elapsed-time targets are defined against the batch window with a margin. | Should | | |
| PT-06 | Criteria are agreed with the business owner before testing. | Must | | |

## 2. Workload Model

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PT-07 | Peak volumes are derived from evidence (logs, forecasts) and the calculation is shown. | Must | | |
| PT-08 | Growth to the target year and seasonal peaks (campaigns, month-end) are included. | Must | | |
| PT-09 | The transaction mix reflects real usage and covers the SLO transactions. | Must | | |
| PT-10 | Think time and pacing are realistic; open or closed model choice is justified. | Should | | |
| PT-11 | Concurrent batch and online load are modeled where they overlap. | Should | | |

## 3. Test Types and Design

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PT-12 | Load, stress, spike, soak, and scalability tests are each planned or explicitly excluded with a reason. | Must | | |
| PT-13 | Each test has a defined ramp-up, steady state, ramp-down, and duration. | Must | | |
| PT-14 | Stress testing includes a recovery check after load is reduced. | Must | | |
| PT-15 | Soak duration is long enough to reveal leaks (typically ≥ 8 hours). | Should | | |
| PT-16 | Scripts validate response content, not only HTTP status. | Must | | |
| PT-17 | Dynamic values (sessions, tokens) are correlated and parameter data avoids unrealistic caching. | Must | | |
| PT-18 | Stop conditions and invalid-run criteria are defined. | Should | | |

## 4. Environment, Data, and Monitoring

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PT-19 | Differences from production (sizing, topology, data volume, external simulators) are documented. | Must | | |
| PT-20 | An extrapolation method is defined if the environment differs from production in size. | Must | | |
| PT-21 | Test data volume and distribution are at production scale for the target date. | Must | | |
| PT-22 | No unmasked production personal data is used. | Must | | |
| PT-23 | External dependencies are simulated with realistic latency and rate limits. | Should | | |
| PT-24 | All tiers are monitored (CPU, memory, GC, pools, DB waits, I/O, network) on a synchronized timeline. | Must | | |
| PT-25 | Load generators are monitored and shown not to be the bottleneck. | Must | | |
| PT-26 | The environment is isolated from other tests during measurement. | Must | | |

## 5. Execution and Analysis

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PT-27 | Each measured run records run ID, build, configuration, and time window. | Must | | |
| PT-28 | Results come from at least two consistent runs for SLO verification. | Must | | |
| PT-29 | Only steady-state data is used for SLO evaluation. | Must | | |
| PT-30 | Bottlenecks are identified with evidence (traces, metrics, query plans), not assumptions. | Must | | |
| PT-31 | Tuning is done one change at a time, and each change's effect is measured. | Should | | |
| PT-32 | Tuning changes are reflected in design documents, IaC, and configuration baselines. | Must | | |

## 6. Report and Capacity

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| PT-33 | Every SLO is reported with target and actual values and a clear met/not-met judgment. | Must | | |
| PT-34 | The breaking point, failure mode, and recovery behavior are reported. | Must | | |
| PT-35 | Headroom at peak and a sizing recommendation are stated. | Must | | |
| PT-36 | Soak results show trends for memory, connections, and latency. | Should | | |
| PT-37 | Residual risks have owners and actions (monitoring, pre-scaling, retest). | Must | | |
| PT-38 | Capacity thresholds for future review are handed over to operations. | Should | | |
| PT-39 | The business owner has accepted the results and residual risks. | Must | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Reviewed document(s) and version | |
| Reviewers | |
| Scope | Plan / Scenario / Report |
| Defects found (Critical / High / Medium / Low) | / / / |
| Decision | Approved / Approved with conditions / Rework required |
| Conditions and follow-up | |
