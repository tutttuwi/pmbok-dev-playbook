# Business Case: AOMS — Aozora Online Order Management System

[English](01-business-case.md) | [日本語](01-business-case.ja.md)

> Filled-in example for the fictional AOMS project. Template: [business-case.md](../../phases/01-concept/templates/business-case.md).

| Item | Value |
|---|---|
| Document ID | AOMS-CON-002 |
| Version | 1.2 |
| Status | Approved |
| Author | Takahashi (PM) |
| Reviewers | Ito (Business owner), Finance Department, PMO |
| Approver | Sato (Sponsor) |
| Last updated | 2027-07-12 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-01-13 | Takahashi | Initial draft based on the concept proposal |
| 1.0 | 2027-01-29 | Takahashi | Approved at G0 (NPV JPY 43M, payback 3.7 years; BEN-01 and BEN-02 only) |
| 1.1 | 2027-03-26 | Takahashi | Re-validated at G1; estimates confirmed, no change to figures |
| 1.2 | 2027-07-12 | Takahashi | CR-003: added BEN-03 (cut-off 15:00 → 17:00); JPY 6M funded from contingency; NPV JPY 95M, payback 3.2 years |

## 1. Purpose of This Document

This business case supports the investment decision for AOMS and defines how benefits will be measured and realized. Aozora Trading Co., Ltd. is fictional; all figures are illustrative. Amounts are in JPY million unless stated otherwise.

## 2. Strategic Alignment

| Strategic goal / policy | Contribution of this project |
|---|---|
| Mid-term plan: digitalize customer touchpoints | Moves 60% of customer orders to a self-service web channel within 6 months of go-live |
| Mid-term plan: raise sales-admin productivity | Frees about 200 staff hours per month from re-keying for customer follow-up |
| Customer service policy: reliable next-day delivery | Fewer wrong deliveries; later cut-off (17:00) for next-day delivery |

## 3. Options Summary

| Option | Summary | Recommended |
|---|---|---|
| A. Do nothing | Keep fax / e-mail / phone ordering and manual re-keying | No |
| B. SaaS B2B ordering portal | Configure a packaged portal; ERP integration by nightly file | No — no real-time stock, cut-off control not supported, file interface keeps errors |
| C. Custom development | Build web order system integrated with ERP via asynchronous messaging | Yes |

## 4. Costs

| Cost item | Type | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
|---|---|---|---|---|---|---|---|
| Development (Mirai Systems + internal) | One-time | 142 | | | | | |
| Infrastructure / cloud | Recurring | 8 | 7 | 7 | 7 | 7 | 7 |
| Licenses / SaaS (monitoring, e-mail service) | Recurring | 2 | 2 | 2 | 2 | 2 | 2 |
| Operations and support staff | Recurring | | 9 | 9 | 9 | 9 | 9 |
| Training and change management | One-time | 6 | | | | | |
| Third-party security assessment | One-time | 4 | | | | | |
| Contingency (10% of total) | One-time | 18 | | | | | |
| **Total** | | **180** | **18** | **18** | **18** | **18** | **18** |

Year 0 is FY2027 (build); go-live is in January 2028. CR-003 (JPY 6M) was paid from the contingency line, so the total stays at JPY 180M.

## 5. Benefits

| ID | Benefit | Type | Metric / baseline → target | Annual value (full run-rate) | Owner | Realization date |
|---|---|---|---|---|---|---|
| BEN-01 | Reduced manual order entry effort | Financial (cost avoidance) | 240 h/month → 40 h/month | 14 (2,400 h × JPY 5,800) | Ito, Head of Sales Administration | Go-live + 3 months |
| BEN-02 | Fewer order errors | Financial (re-delivery, waste, credit notes) | Error rate 3% → 0.5% | 67 (about 7,500 errors/year avoided × JPY 9,000) | Ito, Head of Sales Administration | Go-live + 6 months |
| BEN-03 | Later order cut-off (CR-003) | Financial (gross margin on additional orders) | Cut-off 15:00 → 17:00 | 15 | Sato, Sales Division | Go-live + 12 months |
| OBJ-04 | Customer adoption (leading indicator for all benefits) | Non-financial | Online share 0% → 60% | - | Sales managers | Go-live + 6 months |

Benefits by year (ramp-up follows online adoption):

| Benefit | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
|---|---|---|---|---|---|
| BEN-01 | 8 | 12 | 14 | 14 | 14 |
| BEN-02 | 35 | 56 | 62 | 67 | 70 |
| BEN-03 | 5 | 12 | 14 | 15 | 16 |
| **Total** | **48** | **80** | **90** | **96** | **100** |

## 6. Financial Evaluation

| Indicator | Value | Notes |
|---|---|---|
| Total investment (5 years) | 270 | 180 one-time + 18 × 5 recurring |
| Total benefits (5 years) | 414 | Gross benefits, Years 1–5 |
| Net present value (NPV) | ≈ 95 | Discount rate 5%; net cash flow Y0 −180, Y1–Y5 30 / 62 / 72 / 78 / 82 |
| Return on investment (ROI) | 53% | (414 − 270) / 270 |
| Payback period | ≈ 3.2 years | Cumulative cash flow turns positive in Year 4 |

### 6.1 Cumulative Cash Flow

```mermaid
xychart-beta
    title "AOMS cumulative net cash flow (JPY million)"
    x-axis ["Y0", "Y1", "Y2", "Y3", "Y4", "Y5"]
    y-axis "Amount (JPY million)" -200 --> 160
    line [-180, -150, -88, -16, 62, 144]
```

### 6.2 Sensitivity Analysis

| Scenario | Assumption change | NPV | Payback |
|---|---|---|---|
| Base | As estimated | ≈ 95 | ≈ 3.2 years |
| Pessimistic | Cost +30%, benefits −30%, 3-month delay | ≈ −96 | > 5 years |
| Optimistic | Benefits +20% | ≈ 166 | ≈ 2.7 years |
| Break-even | Benefits −27% | 0 | ≈ 4.4 years |

The investment stays positive unless benefits fall by more than about a quarter. The adoption rate (OBJ-04) is the main driver, so the adoption plan is a key risk response.

## 7. Risks

| ID | Risk | Probability | Impact | Response |
|---|---|---|---|---|
| R-01 | ERP interface specification is delayed | Medium | High | Agree spec date with ERP team; design asynchronous integration so AOMS can be built against a mock |
| R-02 | Morning peak response time targets are not met | Medium | Medium | Load model in design; performance test with two rounds planned |
| R-03 | Online share stays below 60% | Medium | High | Customer onboarding campaign, sales visits to top 200 customers, fax order surcharge review |

## 8. Benefits Realization Plan

| Benefit ID | Measurement method | Data source | Frequency | Report to |
|---|---|---|---|---|
| BEN-01 | Compare staff hours on order entry before and after go-live | Time tracking system | Monthly | Sponsor, steering committee |
| BEN-02 | Count orders corrected after entry (credit notes, re-deliveries) / total orders | ERP correction records | Monthly | Sponsor, steering committee |
| BEN-03 | Share and margin of orders received 15:00–17:00 | AOMS order log, ERP sales | Quarterly | Sponsor |
| OBJ-04 | Online orders / all orders | AOMS order log, ERP order count | Weekly in hypercare, then monthly | Sponsor, sales managers |

## 9. Recommendation and Decision

| Item | Value |
|---|---|
| Recommendation | Approve option C with a budget of JPY 180 million (incl. JPY 18 million contingency) |
| Conditions | Re-validate the business case at G1 and after any approved change request over JPY 3 million |
| Decision | Approved (v1.0 at G0; v1.2 with CR-003) |
| Decided by / date | Sato, Sponsor — 2027-01-29; CR-003 update 2027-07-12 |
