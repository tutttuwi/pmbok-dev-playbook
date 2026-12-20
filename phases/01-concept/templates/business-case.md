# Business Case: {{PROJECT_NAME}}

[English](business-case.md) | [日本語](business-case.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-CON-002 |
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

## 1. Purpose of This Document

> 📝 **Guidance:** The business case justifies the investment. It is a living document: re-validate it at each phase gate and compare actual benefits after release. Reference the [concept proposal](concept-proposal.md) instead of repeating it.

This business case supports the investment decision for {{PROJECT_NAME}} and defines how benefits will be measured and realized.

## 2. Strategic Alignment

| Strategic goal / policy | Contribution of this project |
|---|---|
| Mid-term plan: digitalize customer touchpoints | Moves 80% of B2B orders to self-service web |

## 3. Options Summary

> 📝 **Guidance:** Summarize the options analyzed in the concept proposal and state the recommended option. Only the recommended option and "do nothing" need full financials below.

| Option | Summary | Recommended |
|---|---|---|
| A. Do nothing | Keep manual process | No |
| C. Custom development | Build web order system integrated with ERP | Yes |

## 4. Costs

> 📝 **Guidance:** Include one-time and recurring costs for at least 5 years. Do not forget internal staff time, data migration, training, decommissioning, and security assessments.

| Cost item | Type | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
|---|---|---|---|---|---|---|---|
| Development (vendor + internal) | One-time | | | | | | |
| Infrastructure / cloud | Recurring | | | | | | |
| Licenses / SaaS | Recurring | | | | | | |
| Operations and support staff | Recurring | | | | | | |
| Training and change management | One-time | | | | | | |
| Contingency ({{PERCENT}}%) | One-time | | | | | | |
| **Total** | | | | | | | |

## 5. Benefits

> 📝 **Guidance:** Separate financial (cash) benefits from non-financial benefits. Each benefit needs an owner who is accountable for realizing it after release, and a measurement method.

| ID | Benefit | Type | Metric / baseline → target | Annual value | Owner | Realization date |
|---|---|---|---|---|---|---|
| BEN-01 | Reduced manual order entry effort | Financial (cost avoidance) | 240 h/month → 40 h/month | {{AMOUNT}} | Head of Sales Admin | Release + 3 months |
| BEN-02 | Fewer order errors | Non-financial | Error rate 3% → 0.5% | - | Head of Sales | Release + 6 months |

## 6. Financial Evaluation

> 📝 **Guidance:** Use the organization's discount rate and evaluation horizon. Show the calculation basis so finance can verify it.

| Indicator | Value | Notes |
|---|---|---|
| Total investment (5 years) | | |
| Total benefits (5 years) | | |
| Net present value (NPV) | | Discount rate {{RATE}}% |
| Return on investment (ROI) | | |
| Payback period | | |

### 6.1 Cumulative Cash Flow

```mermaid
xychart-beta
    title "Cumulative net cash flow (example)"
    x-axis ["Y0", "Y1", "Y2", "Y3", "Y4", "Y5"]
    y-axis "Amount (million)" -60 --> 80
    line [-50, -30, -5, 20, 45, 70]
```

### 6.2 Sensitivity Analysis

| Scenario | Assumption change | NPV | Payback |
|---|---|---|---|
| Base | As estimated | | |
| Pessimistic | Cost +30%, benefits -30%, 3-month delay | | |
| Optimistic | Benefits +20% | | |

## 7. Risks

> 📝 **Guidance:** List only risks that materially affect the investment decision. Detailed risks go into the [risk register](../../../management/templates/risk-register.md).

| ID | Risk | Probability | Impact | Response |
|---|---|---|---|---|
| R-01 | ERP API is delayed | Medium | High | Agree on API delivery date in contract; design a file-based fallback |

## 8. Benefits Realization Plan

| Benefit ID | Measurement method | Data source | Frequency | Report to |
|---|---|---|---|---|
| BEN-01 | Compare staff hours on order tasks | Time tracking system | Monthly | Sponsor, steering committee |

## 9. Recommendation and Decision

| Item | Value |
|---|---|
| Recommendation | Approve option C with a budget of {{AMOUNT}} (incl. contingency) |
| Conditions | Re-validate the business case at the end of requirements definition |
| Decision | Approved / Rejected / Deferred |
| Decided by / date | |
