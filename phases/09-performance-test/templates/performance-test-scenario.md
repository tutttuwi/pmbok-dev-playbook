# Performance Test Scenario

[English](performance-test-scenario.md) | [日本語](performance-test-scenario.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-PTS-001 |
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

## 1. Workload Model

> 📝 **Guidance:** Derive the numbers from evidence (production logs, business forecasts) and record the calculation so that reviewers can check it. For internet-facing systems, prefer an open model (fixed arrival rate); for closed user groups (call center, back office), a closed model (fixed number of users with think time) is often more realistic.

### 1.1 Peak Derivation

| Step | Value | Basis |
|---|---|---|
| Daily orders (current) | 25,000 | Last 12 months, 95th percentile day |
| Growth factor | × 1.5 | Business plan FY+1 |
| Peak hour share | 15% of daily | Hourly distribution of access logs |
| Peak 1-minute factor | × 1.2 over hourly average | Minute-level logs |
| Resulting peak order rate | 25,000 × 1.5 × 0.15 / 60 × 1.2 ≈ 113 orders/min | Rounded up to 150 as safety margin (agreed with business owner) |

### 1.2 Transaction Mix

| Business transaction | Share | Peak rate (per min) | SLO ID |
|---|---|---|---|
| Search products | 60% | 900 | SLO-01 |
| View product detail | 25% | 375 | — |
| Submit order | 10% | 150 | SLO-02 |
| Account update | 5% | 75 | — |

```mermaid
pie title "Transaction mix at peak"
    "Search" : 60
    "View detail" : 25
    "Submit order" : 10
    "Account update" : 5
```

## 2. User Journeys (Scripts)

> 📝 **Guidance:** Each journey lists steps, think time, data parameters, and the dynamic values to correlate. Mark the transactions that are measured against SLOs.

| Journey ID | Step | Request | Think time | Parameter data | Measured |
|---|---|---|---|---|---|
| UJ-01 Buy | 1 | GET /search?q={keyword} | 5-10 s | keywords.csv (2,000 terms, Zipf distribution) | SLO-01 |
| UJ-01 Buy | 2 | GET /products/{id} | 8-15 s | From step 1 response | — |
| UJ-01 Buy | 3 | POST /cart | 3-5 s | Quantity 1-3 random | — |
| UJ-01 Buy | 4 | POST /orders | — | customers.csv (unique per VU) | SLO-02 |
| UJ-02 Browse | 1-3 | Search and view only | 5-15 s | keywords.csv | SLO-01 |

Correlation: session token, CSRF token, cart ID. Validation: each response checked for HTTP status and a content assertion (not only status 200).

## 3. Load Profiles per Test Type

```mermaid
xychart-beta
    title "Load profiles (percent of peak over time)"
    x-axis "Minutes" [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
    y-axis "Load % of peak" 0 --> 200
    line [0, 50, 100, 100, 100, 100, 100, 100, 50, 0]
    line [0, 100, 125, 150, 175, 200, 150, 100, 50, 0]
```

> The first line is the load test profile; the second line is the stress test profile (step up beyond peak, then step down to verify recovery).

| Test ID | Type | Ramp-up | Steady state | Ramp-down | Load level | Duration |
|---|---|---|---|---|---|---|
| PT-BL-01 | Baseline | 1 min | 15 min | 1 min | 5 VU | 17 min |
| PT-LD-01 | Load | 15 min | 60 min | 5 min | 100% peak (1,500 req/min) | 80 min |
| PT-ST-01 | Stress | +25% every 10 min | until SLO or error threshold breached | −25% every 5 min | up to 250% | ~ 90 min |
| PT-SP-01 | Spike | 30 s | 5 min at 400% | 30 s | 100% → 400% → 100% | 20 min |
| PT-SK-01 | Soak | 15 min | 12 h | 5 min | 75% peak | 12.5 h |
| PT-SC-01 | Scalability | 15 min | 30 min per node count | 5 min | Load scaled with nodes 2/4/8 | 3 × 50 min |
| PT-BT-01 | Batch volume | — | Batch run | — | 1.2M orders | Until complete |

## 4. Test Data per Scenario

| Data file | Rows | Usage | Uniqueness rule |
|---|---|---|---|
| customers.csv | 50,000 | Login and order | One row per virtual user, no reuse within run |
| keywords.csv | 2,000 | Search | Weighted by real frequency |
| products.csv | 80,000 | Detail view | Random with popularity weighting |

## 5. Measurement Points and Pass/Fail Rules

| Measurement | Source | Rule |
|---|---|---|
| Response time p95 / p99 per transaction | Load tool | Steady-state window only; exclude ramp-up and ramp-down |
| Error rate | Load tool + server logs | Includes HTTP 5xx, timeouts, and failed content assertions |
| Throughput | Load tool | Average over steady state; must reach target ±5% |
| CPU, memory, GC, pools | APM / metrics | Max and p95 during steady state |
| DB waits, slow queries | DB statistics | Top 10 by total time |

## 6. Stop Conditions

- Error rate > 5% for 2 consecutive minutes (except stress test, which records the point and steps down).
- Load generator CPU > 80% (results invalid).
- Impact on shared infrastructure detected by operations.

## 7. Pre-Run and Post-Run Procedure

| Step | Pre-run | Post-run |
|---|---|---|
| 1 | Restore DB snapshot `pt-baseline-YYYYMMDD` | Export load tool results |
| 2 | Restart application nodes; warm up for 5 min if required | Export APM and infrastructure metrics for the window |
| 3 | Verify monitoring and time sync | Record run ID, build, configuration hash |
| 4 | Announce test window to operations | Archive logs to results store |
