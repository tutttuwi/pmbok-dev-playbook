# Detailed Design Document: {{COMPONENT_NAME}}

[English](detailed-design-document.md) | [日本語](detailed-design-document.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DD-001 |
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

## 1. Introduction

### 1.1 Purpose and Scope

> 📝 **Guidance:** State which subsystem or component this document covers and what is explicitly out of scope. One document per component keeps reviews manageable.

### 1.2 Related Documents

| Document | ID / Link | Relationship |
|---|---|---|
| Basic design document | {{PROJECT}}-BD-001 | Parent design |
| API specification | {{PROJECT}}-DD-002 | Detailed API contract |
| Physical database design | {{PROJECT}}-DD-003 | Tables used by this component |

## 2. Component Overview

> 📝 **Guidance:** Summarize responsibilities in 3-5 bullets. Show where the component sits and which components it depends on. Dependencies must follow the layering rule (no upward or cyclic references).

```mermaid
flowchart LR
    UI["Web UI"] --> API["Order API<br/>(this component)"]
    API --> SVC["Order Service"]
    SVC --> REPO["Order Repository"]
    SVC --> PAY["Payment Gateway Client"]
    REPO --> DB[("Order DB")]
```

## 3. Module Structure

| Module / Package | Layer | Responsibility | Depends on |
|---|---|---|---|
| `order.api` | Presentation | HTTP handlers, request validation, mapping to DTOs | `order.application` |
| `order.application` | Application | Use cases, transaction boundaries | `order.domain` |
| `order.domain` | Domain | Entities, value objects, business rules | (none) |
| `order.infrastructure` | Infrastructure | DB access, external clients | `order.domain` |

## 4. Class Design

> 📝 **Guidance:** Draw only the classes that carry business logic or form a shared contract. Do not list every DTO. Describe invariants that each class guarantees.

```mermaid
classDiagram
    class Order {
        +OrderId id
        +CustomerId customerId
        +OrderStatus status
        +Money total
        +addLine(product, qty)
        +confirm()
        +cancel(reason)
    }
    class OrderLine {
        +ProductId productId
        +int quantity
        +Money unitPrice
        +subtotal() Money
    }
    class OrderRepository {
        <<interface>>
        +findById(OrderId) Order
        +save(Order)
    }
    class PlaceOrderUseCase {
        +execute(PlaceOrderCommand) OrderId
    }
    Order "1" *-- "1..*" OrderLine
    PlaceOrderUseCase --> OrderRepository
    PlaceOrderUseCase --> Order
```

| Class | Responsibility | Key invariants |
|---|---|---|
| `Order` | Aggregate root for an order | Total equals the sum of line subtotals; status changes only through `confirm()` / `cancel()` |
| `PlaceOrderUseCase` | Coordinates stock check, payment authorization, and persistence | Runs in a single transaction; publishes `OrderPlaced` after commit |

## 5. Processing Design

### 5.1 Sequence: Place Order

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant A as Order API
    participant U as PlaceOrderUseCase
    participant R as OrderRepository
    participant P as Payment Gateway
    C->>A: POST /orders (Idempotency-Key)
    A->>A: Validate request
    A->>U: execute(command)
    U->>R: Check stock and reserve
    U->>P: Authorize payment
    alt Authorization succeeded
        P-->>U: authId
        U->>R: save(order CONFIRMED)
        U-->>A: orderId
        A-->>C: 201 Created
    else Authorization declined
        P-->>U: declined
        U->>R: Release reservation
        U-->>A: PaymentDeclinedError
        A-->>C: 402 Payment Required
    end
```

### 5.2 Processing Logic

> 📝 **Guidance:** Describe non-trivial logic step by step or in pseudo-code. Reference business rule IDs from the requirements definition.

| Step | Logic | Business rule |
|---|---|---|
| 1 | Reject if any quantity is less than 1 or greater than 99 | BR-012 |
| 2 | Apply the customer discount rate before tax; round half up to the nearest yen | BR-020 |

### 5.3 State Transitions

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> CONFIRMED: confirm()
    DRAFT --> CANCELLED: cancel()
    CONFIRMED --> SHIPPED: ship()
    CONFIRMED --> CANCELLED: cancel() before shipping
    SHIPPED --> [*]
    CANCELLED --> [*]
```

## 6. Cross-Cutting Design

| Concern | Design decision |
|---|---|
| Transactions | One transaction per use case; external calls made before commit are compensated on failure |
| Error handling | Domain errors map to HTTP status in the API layer; unexpected errors return 500 with a correlation ID |
| Logging | Structured JSON; log use case start/end at INFO, never log card numbers or tokens |
| Concurrency | Optimistic locking with a `version` column; retry once on conflict |
| Configuration | Timeouts and retry counts are externalized; no hard-coded endpoints |
| Security | Authorization checked in the application layer by order owner; input validated at the API boundary |

## 7. Error and Exception Design

| Error code | Condition | HTTP status | Message key | Retry |
|---|---|---|---|---|
| ORD-E001 | Quantity out of range | 400 | `order.quantity.invalid` | No |
| ORD-E010 | Payment declined | 402 | `order.payment.declined` | No |
| ORD-E900 | Payment gateway timeout | 503 | `system.unavailable` | Yes (client) |

## 8. Traceability

| Requirement ID | Basic design ID | Design element (this document) |
|---|---|---|
| FR-031 | BD-SCR-005 | §5.1 Place Order, `PlaceOrderUseCase` |

## 9. Integration Test Considerations

> 📝 **Guidance:** List internal interfaces and integration points that the integration test must cover, and any stubs required.

- `PlaceOrderUseCase` with real `OrderRepository` and stubbed Payment Gateway (approve / decline / timeout).

## 10. Open Issues

| No. | Issue | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Confirm the retry policy with the payment provider | Tech Lead | YYYY-MM-DD | Open |
