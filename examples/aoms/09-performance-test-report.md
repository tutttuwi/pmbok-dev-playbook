# Performance Test Report: AOMS

[English](09-performance-test-report.md) | [日本語](09-performance-test-report.ja.md)

> Filled-in example for the fictional AOMS project. Template: [performance-test-report.md](../../phases/09-performance-test/templates/performance-test-report.md).

| Item | Value |
|---|---|
| Document ID | AOMS-PTR-001 |
| Version | 1.0 |
| Status | Approved |
| Author | Watanabe (Architect / Tech lead) |
| Reviewers | Kobayashi (QA lead), Yamamoto (Ops lead), Mirai Systems performance engineer |
| Approver | Takahashi (PM) |
| Last updated | 2027-11-02 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-10-15 | Watanabe | Round 1 results: SLO-01 and SLO-06 not met |
| 0.5 | 2027-10-22 | Watanabe | Bottleneck analysis and tuning T-01 to T-04 |
| 1.0 | 2027-11-02 | Watanabe | Round 2 results; all SLOs met; approved |

## 1. Executive Summary

Round 1 failed: the order list page reached p95 2.8 s against the 2.0 s target, and API CPU reached 78% at peak. The causes were an N+1 query when loading order lines and a missing index on the order table. After tuning, round 2 met all six SLOs at the morning peak (300 orders/hour, 200 concurrent users): the slowest page (order list) is at p95 1.4 s, and order submission at p95 0.64 s. The system holds up to about 2.4× peak before it degrades. **Recommendation: proceed**, with scheduled pre-scaling before the morning peak (PR-02).

| Item | Value |
|---|---|
| Test period | 2027-10-11 to 2027-10-29 (round 1: 10-11 to 10-15, tuning: 10-18 to 10-22, round 2: 10-25 to 10-29) |
| Tested build / configuration | Round 1: v1.0.0-rc.2; round 2: v1.0.0-rc.3 / infrastructure config tag `perf-r2` |
| SLOs met | 6 of 6 (round 2); 4 of 6 in round 1 |
| Headroom at peak | 2.4× (breaking point at about 240% of peak) |
| Recommendation | Proceed with conditions (scheduled pre-scaling, PR-02) |

## 2. Results Against SLOs

Workload model: morning peak 08:00–10:00 JST, 300 orders/hour, 200 concurrent users, 2.5 page views per second per 100 users; data volume equal to 7 years of orders (retention requirement).

| SLO ID | Transaction | Target | Round 1 | Round 2 | Result |
|---|---|---|---|---|---|
| SLO-01 | Page response p95, slowest screen | ≤ 2.0 s | 2.8 s (order list) | 1.4 s (order list) | Met in round 2 |
| SLO-02 | Order submit API p95 at peak | ≤ 1.0 s | 0.82 s | 0.64 s | Met |
| SLO-03 | Throughput at peak | ≥ 300 orders/hour with 200 users | 300 | 300 | Met |
| SLO-04 | Error rate | < 0.1% | 0.04% | 0.01% | Met |
| SLO-05 | Customer master batch (IF-004) | ≤ 30 min | 18 min | 17 min | Met |
| SLO-06 | API CPU at peak | ≤ 70% | 78% | 52% | Met in round 2 |

## 3. Results by Test Type

### 3.1 Load Test

```mermaid
xychart-beta
    title "Order list page p95 during 60-minute peak load (ms)"
    x-axis "Minutes of steady state" [0, 10, 20, 30, 40, 50, 60]
    y-axis "p95 ms" 0 --> 3000
    line [2650, 2780, 2820, 2760, 2840, 2800, 2790]
    line [1350, 1420, 1380, 1410, 1390, 1400, 1380]
```

Upper line: round 1; lower line: round 2. No periodic spikes in round 2. In round 1 the p95 rose with the number of order lines per customer, which pointed to the N+1 query (T-01).

### 3.2 Stress Test

Round 2, autoscaling maximum 8 API pods.

| Load level | Throughput (orders/hour) | Order submit p95 (ms) | Error rate | Saturated resource |
|---|---|---|---|---|
| 100% | 300 | 640 | 0.01% | — |
| 150% | 450 | 700 | 0.01% | — |
| 200% | 600 | 910 | 0.03% | DB CPU 71% |
| 250% | 735 | 1,850 | 0.6% | DB connection pool 100% |
| 300% | 760 (plateau) | 5,200 | 7.4% | Pool exhausted, request queueing |

- Breaking point: about 240% of peak. Failure mode: queueing and timeouts; no lost or duplicated orders (checked against the order table and the ERP simulator).
- Recovery: latency returned to baseline within 2 minutes after load was reduced to 100%.

### 3.3 Spike Test

- 2× peak (400 users) applied within 1 minute at 08:00: autoscaling went from 3 to 6 pods in 2.5 minutes. Order submit p95 peaked at 1.6 s during the first 3 minutes; error rate 0.2% in that period. See residual risk PR-02.

### 3.4 Soak Test

- 8 hours at 70% of peak (simulating 06:00–14:00): heap after full GC stable (±3%), DB connections stable, message queue depth below 40, p95 drift below 5%. No leak detected.

### 3.5 Scalability Test

| API pods | Throughput (requests/s at saturation) | Scalability factor vs. 2 pods |
|---|---|---|
| 2 | 95 | 1.00 |
| 4 | 182 | 0.96 |
| 8 | 340 | 0.89 |

## 4. Bottleneck Analysis and Tuning

| No. | Symptom | Evidence | Root cause | Change | Effect |
|---|---|---|---|---|---|
| T-01 | Order list p95 2.8 s at 100% | Trace: up to 180 SQL statements per request | N+1 query when loading order lines | Batch fetch of order lines (one query per page) | p95 2.8 s → 1.9 s |
| T-02 | Order list p95 still 1.9 s | Query plan: sequential scan on `orders` | Missing composite index | Index on (customer_id, ordered_at DESC) | p95 1.9 s → 1.4 s |
| T-03 | API CPU 78% at peak | CPU profile: 45% in ORM object mapping | Side effect of T-01 | Resolved by T-01 | CPU 78% → 52% |
| T-04 | Stock display p95 600 ms | Trace: synchronous ERP call (IF-002) for every product tile | No cache | Redis cache, 60 s TTL (ADR-003) | Hit rate 92%; p95 45 ms |

The index and fetch rules were added to the detailed design (DB design and API specification), and the query-count check was added to the CI integration tests.

## 5. Resource Utilization at Peak

| Tier | CPU avg / max | Memory | Key pool / queue | Notes |
|---|---|---|---|---|
| API (4 pods at peak) | 52% / 63% | 61% heap | DB pool 16/25 per pod | |
| DB (managed PostgreSQL) | 38% / 49% | Buffer hit 99.4% | Connections 64/200 | Top wait: none significant after T-02 |
| Redis cache | 12% / 18% | 35% | Hit rate 92% | |
| Message queue (ERP IF-001) | — | — | Max depth 35; consumer lag < 2 s | |

## 6. Environment Differences and Extrapolation

| Difference | Treatment | Confidence |
|---|---|---|
| ERP (IF-002, IF-001) replaced by a simulator with 300 ms response (production measured 250–400 ms) | Results valid if ERP stays within the measured range | Medium |
| Carrier API (IF-003) replaced by a stub | Shipment calls are asynchronous and do not affect page response | High |
| Same instance classes as production; CDN not used in test | Static content results are conservative | High |

## 7. Capacity and Sizing Recommendations

- Production: API pods minimum 3, maximum 8; scheduled minimum 4 from 07:30 to 10:30 JST. DB and Redis instance classes as tested.
- Expected headroom: 2.4× of the defined peak. Review capacity when online orders exceed 2,000 per day or the hourly peak exceeds 500 orders.

## 8. Residual Risks and Open Items

| ID | Description | Impact | Owner | Action |
|---|---|---|---|---|
| PR-01 | Real ERP response time under month-end load not measured | Slower order confirmation at month-end peak | Watanabe | Monitor IF-001 consumer lag and IF-002 latency in hypercare; joint review with ERP team after first month-end |
| PR-02 | Autoscaling takes 2.5 min during a sudden spike | Higher latency in the first minutes of the morning peak | Yamamoto | Scheduled pre-scaling from 07:30 (in operations runbook) |

## 9. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| Performance test lead | Mirai Systems performance engineer | 2027-11-02 | Approved |
| Architect / Tech lead | Watanabe | 2027-11-02 | Approved |
| Business owner | Ito | 2027-11-02 | Approved |
| PM | Takahashi | 2027-11-02 | Approved with condition PR-02 |
