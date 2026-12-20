# Performance Test Report

[English](performance-test-report.md) | [日本語](performance-test-report.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-PTR-001 |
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

## 1. Executive Summary

> 📝 **Guidance:** Answer in plain words: Are the SLOs met at peak? What is the headroom? What was tuned? What risks remain? What is the recommendation?

| Item | Value |
|---|---|
| Test period | YYYY-MM-DD to YYYY-MM-DD |
| Tested build / configuration | {{VERSION}} / config hash {{HASH}} |
| SLOs met | 6 of 6 |
| Headroom at peak | 1.8× (breaking point at 180% of peak) |
| Recommendation | Proceed / Proceed with conditions / Do not proceed |

## 2. Results Against SLOs

| SLO ID | Transaction | Target | Run 1 | Run 2 | Result |
|---|---|---|---|---|---|
| SLO-01 | Search p95 / p99 | ≤ 500 / ≤ 1,000 ms | 320 / 610 ms | 335 / 640 ms | Met |
| SLO-02 | Order p95 / p99 | ≤ 800 / ≤ 1,500 ms | 710 / 1,320 ms | 690 / 1,280 ms | Met |
| SLO-03 | Error rate | < 0.1% | 0.02% | 0.03% | Met |
| SLO-04 | Throughput | ≥ 1,500 req/min | 1,540 | 1,535 | Met |
| SLO-05 | Settlement batch | ≤ 90 min | 74 min | 76 min | Met |
| SLO-06 | App CPU at peak | ≤ 70% | 64% | 66% | Met |

## 3. Results by Test Type

### 3.1 Load Test

> 📝 **Guidance:** Show latency percentiles over time during steady state, not only the summary. Mention any periodic spikes and their cause (GC, batch, cache expiry).

```mermaid
xychart-beta
    title "Order submission p95 latency during load test (ms)"
    x-axis "Minutes of steady state" [0, 10, 20, 30, 40, 50, 60]
    y-axis "p95 ms" 0 --> 1000
    line [650, 700, 690, 720, 705, 690, 710]
```

### 3.2 Stress Test

| Load level | Throughput (req/min) | Order p95 (ms) | Error rate | Saturated resource |
|---|---|---|---|---|
| 100% | 1,540 | 710 | 0.02% | — |
| 150% | 2,290 | 980 | 0.05% | DB CPU 78% |
| 175% | 2,650 | 1,600 | 0.4% | DB connection pool 100% |
| 200% | 2,700 (plateau) | 4,800 | 6.1% | Pool exhausted, request queueing |

- Breaking point: ~180% of peak. Failure mode: queueing with timeouts; no data corruption.
- Recovery: latency returned to baseline within 3 minutes after load reduced to 100%.

### 3.3 Spike Test

- 400% spike for 5 minutes: p95 peaked at 2.4 s; autoscaling added 4 nodes in 3.5 minutes; error rate 0.8% during the first 2 minutes. See residual risk PR-02.

### 3.4 Soak Test

- 12 hours at 75% peak: heap after full GC stable (±3%); DB connections stable; p95 drift < 5%. No leak detected.

### 3.5 Scalability Test

| App nodes | Throughput (req/min) | Scalability factor vs. 2 nodes |
|---|---|---|
| 2 | 820 | 1.00 |
| 4 | 1,560 | 0.95 |
| 8 | 2,900 | 0.88 |

## 4. Bottleneck Analysis and Tuning

> 📝 **Guidance:** One row per change. Record the evidence (metric, trace, query plan), the change, and the measured effect. Reflect accepted changes in design documents and configuration baselines.

| No. | Symptom | Evidence | Root cause | Change | Effect |
|---|---|---|---|---|---|
| T-01 | Order p95 1.9 s at 100% | Trace: 60% time in `SELECT ... FROM order_items` | Missing composite index | Added index (order_id, status) | p95 → 900 ms |
| T-02 | Pool wait at 120% | Pool usage 100%, DB CPU 45% | Pool size 20 too small | Pool 20 → 40 | p95 → 710 ms |
| T-03 | GC pauses 800 ms every 5 min | GC logs | Heap too small for cache | Heap 4 → 6 GB; G1 tuned | Pauses < 150 ms |

## 5. Resource Utilization at Peak

| Tier | CPU avg / max | Memory | Key pool / queue | Notes |
|---|---|---|---|---|
| Web | 35% / 48% | 40% | — | |
| App | 64% / 71% | 70% heap | DB pool 28/40 | |
| DB | 58% / 66% | 75% buffer hit 99.2% | Active sessions 52 | Top wait: I/O on order_items |

## 6. Environment Differences and Extrapolation

| Difference | Treatment | Confidence |
|---|---|---|
| App nodes 4 vs. 8 in production | Linear extrapolation with factor 0.88 from scalability test | Medium |
| CDN bypassed | Results conservative for static content | High |

## 7. Capacity and Sizing Recommendations

- Production: 8 app nodes (4 vCPU / 16 GB), DB pool 40 per node, autoscaling minimum 6.
- Expected headroom at FY+1 peak: 1.8×; review capacity when daily orders exceed 70,000.

## 8. Residual Risks and Open Items

| ID | Description | Impact | Owner | Action |
|---|---|---|---|---|
| PR-01 | Payment provider rate limit at 100 req/s not verified with real provider | Order failures at extreme peak | Tech lead | Monitor 429 rate after go-live; request limit increase |
| PR-02 | Autoscaling takes 3.5 min during spikes | Higher latency in first minutes of campaign | Ops | Pre-scale before announced campaigns |

## 9. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| Performance test lead | | | |
| Architect / Tech lead | | | |
| Business owner | | | |
| PM | | | |
