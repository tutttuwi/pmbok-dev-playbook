# Unit Test Specification: {{MODULE_NAME}}

[English](unit-test-specification.md) | [日本語](unit-test-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-UT-002-{{MODULE}} |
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

> 📝 **Guidance:** Use this document to show **how** test cases were derived. If your tests are automated, the test code is the executable specification: keep the case IDs below in test names or tags (for example `UT-ORD-012`) so results can be traced, and avoid copying every assertion into this document.

## 1. Test Target

| Item | Value |
|---|---|
| Module / class | `order.domain.PriceCalculator` |
| Function under test | `calculate(lines, customerRank, couponCode)` |
| Design reference | {{PROJECT}}-DD-001 §5.2, business rules BR-020 to BR-024 |
| Risk level | High |
| Test file | `test/order/domain/PriceCalculatorTest.{{EXT}}` |

## 2. Specification Summary

> 📝 **Guidance:** Restate the inputs, outputs, and rules that the tests are based on. If the design is ambiguous, raise a question rather than guessing.

| Input / condition | Valid values | Rule |
|---|---|---|
| Quantity per line | 1-99 | BR-012: reject outside range |
| Subtotal before discount | 0-9,999,999 JPY | — |
| Customer rank | `STANDARD`, `SILVER`, `GOLD` | BR-021: discount 0%, 5%, 10% |
| Coupon | Valid / expired / none | BR-022: 500 JPY off if subtotal ≥ 3,000 JPY |
| Rounding | — | BR-020: round half up to 1 JPY after discount |

## 3. Test Design

### 3.1 Equivalence Partitioning

| Input | Partition ID | Partition | Valid / Invalid | Representative value |
|---|---|---|---|---|
| Quantity | EP-Q1 | 1-99 | Valid | 10 |
| Quantity | EP-Q2 | ≤ 0 | Invalid | -1 |
| Quantity | EP-Q3 | ≥ 100 | Invalid | 150 |
| Customer rank | EP-R1 | `STANDARD` | Valid | `STANDARD` |
| Customer rank | EP-R2 | `SILVER` | Valid | `SILVER` |
| Customer rank | EP-R3 | `GOLD` | Valid | `GOLD` |
| Customer rank | EP-R4 | Unknown / null | Invalid | `null` |

### 3.2 Boundary Value Analysis

| Input | Boundary | Values tested |
|---|---|---|
| Quantity | Lower bound 1 | 0, 1, 2 |
| Quantity | Upper bound 99 | 98, 99, 100 |
| Subtotal for coupon | Threshold 3,000 JPY | 2,999, 3,000, 3,001 |

### 3.3 Decision Table (Coupon Discount, BR-022)

| Condition / action | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Coupon present | Y | Y | Y | N |
| Coupon valid (not expired) | Y | Y | N | — |
| Subtotal ≥ 3,000 JPY | Y | N | — | — |
| **Action: apply 500 JPY discount** | X | | | |
| **Action: return coupon warning** | | X | X | |
| **Action: no coupon processing** | | | | X |

### 3.4 State Transitions (if applicable)

> 📝 **Guidance:** For stateful objects, cover every valid transition at least once and at least one invalid transition per state (0-switch coverage).

## 4. Test Cases

| Case ID | Technique / ref | Precondition | Input | Expected result | Priority | Result | Date | Tester | Defect ID |
|---|---|---|---|---|---|---|---|---|---|
| UT-ORD-001 | EP-Q1 | — | qty 10, price 1,000, `STANDARD` | Total 10,000 | High | Pass | YYYY-MM-DD | | |
| UT-ORD-002 | BVA lower | — | qty 1 | Accepted | High | Pass | YYYY-MM-DD | | |
| UT-ORD-003 | BVA lower | — | qty 0 | `ORD-E001` raised | High | Pass | YYYY-MM-DD | | |
| UT-ORD-004 | BVA upper | — | qty 99 | Accepted | High | Pass | YYYY-MM-DD | | |
| UT-ORD-005 | BVA upper | — | qty 100 | `ORD-E001` raised | High | Fail | YYYY-MM-DD | | DEF-0123 |
| UT-ORD-006 | EP-R3 | — | subtotal 10,000, `GOLD` | Total 9,000 | High | Pass | YYYY-MM-DD | | |
| UT-ORD-007 | DT R1 | Coupon valid | subtotal 3,000 | Total 2,500 | High | Pass | YYYY-MM-DD | | |
| UT-ORD-008 | DT R2 + BVA | Coupon valid | subtotal 2,999 | Total 2,999, warning `CPN-W01` | Medium | Pass | YYYY-MM-DD | | |
| UT-ORD-009 | DT R3 | Coupon expired | subtotal 5,000 | Total 5,000, warning `CPN-W02` | Medium | Pass | YYYY-MM-DD | | |
| UT-ORD-010 | DT R4 | No coupon | subtotal 5,000 | Total 5,000 | Low | Pass | YYYY-MM-DD | | |
| UT-ORD-011 | Rounding BR-020 | `SILVER` | subtotal 1,010 | Total 960 (959.5 rounded up) | High | Pass | YYYY-MM-DD | | |
| UT-ORD-012 | EP-R4 (error) | — | rank `null` | Validation error raised | Medium | Pass | YYYY-MM-DD | | |

> 📝 **Guidance:** Result is `Pass`, `Fail`, `Blocked`, or `Not run`. Write expected results as concrete values, never "works correctly".

## 5. Test Doubles and Test Data

| Dependency | Double type | Behavior configured |
|---|---|---|
| `CouponRepository` | Stub | Returns valid, expired, or no coupon |
| `Clock` | Fixed clock | `2026-04-01T00:00:00Z` |

## 6. Coverage Result

| Module | Statement (C0) | Branch (C1) | Target C0 / C1 | Judgment |
|---|---|---|---|---|
| `PriceCalculator` | 97% | 92% | 95% / 90% | Met |

## 7. Review Comments

| No. | Comment | Response | Status |
|---|---|---|---|
| 1 | Add a case for the maximum subtotal 9,999,999 | Added UT-ORD-013 | Closed |
