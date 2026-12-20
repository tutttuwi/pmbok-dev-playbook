# Performance Test Plan

[English](performance-test-plan.md) | [日本語](performance-test-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-PTP-001 |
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

## 1. Objectives

> 📝 **Guidance:** State what decisions this test supports (go-live, sizing, architecture validation) and which non-functional requirements it verifies.

- Verify that {{SYSTEM_NAME}} meets the performance SLOs at the expected peak of {{TARGET_YEAR}}.
- Identify the breaking point and confirm recovery behavior.
- Provide sizing recommendations for production.

## 2. Acceptance Criteria (SLOs)

> 📝 **Guidance:** Each criterion needs a metric, a percentile, a threshold, and a load condition. Trace each row to a non-functional requirement ID.

| ID | Transaction | Metric | Threshold | Load condition | NFR ref |
|---|---|---|---|---|---|
| SLO-01 | Search products | Response time p95 / p99 | ≤ 500 ms / ≤ 1,000 ms | 1,200 req/min | NFR-PF-001 |
| SLO-02 | Submit order | Response time p95 / p99 | ≤ 800 ms / ≤ 1,500 ms | 150 orders/min (within 1,500 req/min mix) | NFR-PF-002 |
| SLO-03 | All online | Error rate | < 0.1% | Peak load | NFR-PF-005 |
| SLO-04 | All online | Throughput sustained | ≥ 1,500 req/min | 60 min | NFR-PF-003 |
| SLO-05 | Nightly settlement batch | Elapsed time | ≤ 90 min (window 120 min) | 1.2M orders | NFR-PF-010 |
| SLO-06 | App tier | CPU utilization | ≤ 70% at peak | Peak load | NFR-CP-002 |

## 3. Test Types and Scope

| Test type | In scope | Purpose | Profile summary |
|---|---|---|---|
| Baseline | Yes | Reference values at low load | 1-5 users, 15 min |
| Load | Yes | SLO verification at peak | Ramp 15 min, hold 60 min at 100% peak |
| Stress | Yes | Breaking point and recovery | +25% steps every 10 min to failure, then step down |
| Spike | Yes | Campaign burst | 1× → 4× in 30 s, hold 5 min |
| Soak / endurance | Yes | Stability | 75% peak for 12 h |
| Scalability | Yes | Horizontal scaling | 2 → 4 → 8 app nodes |
| Volume / batch | Yes | Batch window | Production-scale data |

Out of scope: {{OUT_OF_SCOPE}} (for example, client-side rendering performance, covered by front-end budget checks).

## 4. Workload Model Summary

> 📝 **Guidance:** Summarize here; details go in the scenario document. State the data sources (production logs, business forecasts) and assumptions.

| Item | Value | Source / assumption |
|---|---|---|
| Registered users | 500,000 | Business forecast FY+1 |
| Peak concurrent sessions | 6,000 | Current logs × growth 1.5 |
| Peak arrival rate | 1,500 req/min | Peak hour of the year (campaign day) |
| Transaction mix | Search 60%, view 25%, order 10%, account 5% | Access log analysis |
| Think time | 5-15 s (random uniform) | Session analysis |

## 5. Environment and Parity

| Component | Production | Performance environment | Difference / extrapolation |
|---|---|---|---|
| App servers | 8 × 4 vCPU / 16 GB | 4 × 4 vCPU / 16 GB | Half size; scalability test confirms linearity |
| Database | 16 vCPU / 128 GB, 2 TB | Same | None |
| External payment | Real provider | Simulator with 200 ms latency, 100 req/s limit | Latency from EIT measurements |
| CDN / WAF | Enabled | Bypassed | CDN offload not measured |

## 6. Test Data

| Data | Volume | Generation method | Notes |
|---|---|---|---|
| Customers | 500,000 | Synthetic generator | No production personal data |
| Products | 80,000 | Copy of master with masking | |
| Orders (history) | 36 months, 25M rows | Generator with seasonal distribution | For index and query plan realism |

## 7. Tools and Monitoring

> 📝 **Guidance:** Tools are examples; choose by protocol support, scripting skills, and scale needed.

| Purpose | Tool (example) |
|---|---|
| Load generation | k6 / JMeter / Gatling / Locust |
| APM and tracing | {{APM_TOOL}} |
| Infrastructure metrics | {{METRICS_TOOL}} |
| DB analysis | Slow query log, execution plans, wait statistics |
| Results storage | {{RESULT_STORE}} |

Monitoring rules: all hosts NTP-synchronized; metrics at 10 s resolution or better; load generators monitored (CPU < 70%).

## 8. Execution Approach

```mermaid
flowchart LR
    B["Baseline"] --> L1["Load run 1"]
    L1 --> T{"SLOs met?"}
    T -- "No" --> TU["Tune (one change)"] --> L1
    T -- "Yes" --> L2["Load run 2 (confirm)"]
    L2 --> S["Stress"] --> SP["Spike"] --> SC["Scalability"] --> SO["Soak"]
    SO --> BT["Batch volume"]
```

- Each run is repeated at least twice; results are accepted if p95 differs by less than 10% between runs.
- The environment is reset (data restore, cache flush, restart) before each measured run unless the test requires warm state.

## 9. Entry and Exit Criteria

| Criterion | Definition |
|---|---|
| Entry | Functional tests passed for in-scope transactions; environment and monitoring verified; data loaded |
| Suspension | Functional defect blocks a scenario; environment shared with other tests during measurement |
| Exit | All SLOs met in confirmed load runs; stress, soak, scalability evaluated; residual risks accepted |

## 10. Schedule, Roles, and Cost

| Item | Value |
|---|---|
| Environment booking | YYYY-MM-DD to YYYY-MM-DD |
| Estimated cost (environment + tool licenses) | {{COST}} |
| Performance test lead | |
| Tuning support (DBA, infrastructure, developers) | |

## 11. Risks

| ID | Risk | Response |
|---|---|---|
| R-PT-01 | Environment smaller than production | Scalability test to validate extrapolation; final check in SIT environment |
| R-PT-02 | Architecture-level bottleneck found late | Early smoke performance test during implementation |
| R-PT-03 | Tuning time exceeds plan | Reserve 30% of schedule for tuning cycles |
