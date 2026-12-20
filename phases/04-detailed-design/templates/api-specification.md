# API Specification: {{API_NAME}}

[English](api-specification.md) | [日本語](api-specification.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-DD-002 |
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

> 📝 **Guidance:** The machine-readable OpenAPI file (for example `api/openapi.yaml`) is the **source of truth**. This document explains the design rules and decisions around it. Do not duplicate every field here; generate reference documentation from the OpenAPI file and link to it.

## 1. Overview

| Item | Value |
|---|---|
| API name | {{API_NAME}} |
| OpenAPI file | `api/openapi.yaml` (repository path) |
| Base URL | `https://api.example.com/v1` |
| Consumers | Web UI, mobile app, partner systems |
| Style | REST over HTTPS, JSON (UTF-8) |
| Owner team | {{TEAM}} |

## 2. Common Rules

| Topic | Rule |
|---|---|
| Authentication | OAuth 2.0 Bearer token (JWT); scopes per resource (`orders:read`, `orders:write`) |
| Versioning | Major version in the path (`/v1`); additive changes only within a major version |
| Naming | Plural nouns for resources, kebab-case paths, camelCase JSON properties |
| Date and time | ISO 8601 with offset (`2026-04-01T09:00:00+09:00`); store in UTC |
| Pagination | Cursor based: `?limit=50&cursor=...`; maximum `limit` 200 |
| Idempotency | `POST` that creates resources accepts `Idempotency-Key`; duplicates within 24 h return the original result |
| Rate limiting | 100 requests/min per client; `429` with `Retry-After` |
| Correlation | `X-Request-Id` accepted and echoed; generated if absent |
| Deprecation | `Deprecation` and `Sunset` headers at least 6 months before removal |

## 3. Endpoint List

| ID | Method | Path | Summary | Auth scope | Idempotent | Req. ID |
|---|---|---|---|---|---|---|
| API-ORD-001 | POST | `/orders` | Create an order | `orders:write` | With key | FR-031 |
| API-ORD-002 | GET | `/orders/{orderId}` | Get an order | `orders:read` | Yes | FR-032 |
| API-ORD-003 | GET | `/orders` | Search orders | `orders:read` | Yes | FR-033 |
| API-ORD-004 | POST | `/orders/{orderId}/cancel` | Cancel an order | `orders:write` | Yes | FR-034 |

## 4. Endpoint Specification

> 📝 **Guidance:** Write this section only for endpoints whose behavior needs explanation beyond the OpenAPI file (business rules, side effects, ordering, consistency). Keep field-level definitions in OpenAPI.

### 4.1 API-ORD-001 Create an Order

| Item | Description |
|---|---|
| Method / Path | `POST /orders` |
| Preconditions | Customer is active; all products are on sale |
| Processing | Validates lines, reserves stock, authorizes payment, persists the order |
| Postconditions | Order is `CONFIRMED`; `OrderPlaced` event is published |
| Side effects | Stock reservation; payment authorization |
| Timeout (server) | 10 s (payment gateway call 5 s) |
| Expected volume | Peak 30 requests/s |

| Status | Condition | Error code |
|---|---|---|
| 201 | Created | — |
| 400 | Validation error | ORD-E001 |
| 401 / 403 | Missing token / insufficient scope | AUTH-E001 / AUTH-E003 |
| 402 | Payment declined | ORD-E010 |
| 409 | Same `Idempotency-Key` with a different body | ORD-E020 |
| 503 | Dependency unavailable | ORD-E900 |

### 4.2 OpenAPI Snippet

```yaml
openapi: 3.1.0
info:
  title: Order API
  version: 1.0.0
paths:
  /orders:
    post:
      operationId: createOrder
      summary: Create an order
      security:
        - bearerAuth: [orders:write]
      parameters:
        - name: Idempotency-Key
          in: header
          required: true
          schema:
            type: string
            maxLength: 64
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateOrderRequest'
      responses:
        '201':
          description: Created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Order'
        '400':
          $ref: '#/components/responses/ValidationError'
components:
  schemas:
    CreateOrderRequest:
      type: object
      required: [customerId, lines]
      properties:
        customerId:
          type: string
          format: uuid
        lines:
          type: array
          minItems: 1
          maxItems: 50
          items:
            type: object
            required: [productId, quantity]
            properties:
              productId:
                type: string
              quantity:
                type: integer
                minimum: 1
                maximum: 99
```

## 5. Error Model

All errors use one envelope (compatible with RFC 9457 Problem Details).

```json
{
  "type": "https://api.example.com/errors/ORD-E001",
  "title": "Invalid quantity",
  "status": 400,
  "code": "ORD-E001",
  "detail": "quantity must be between 1 and 99",
  "instance": "/orders",
  "requestId": "9f1c2d3e-..."
}
```

> 📝 **Guidance:** Never return stack traces, SQL, or internal host names in error responses.

## 6. Non-Functional Requirements per API

| Endpoint ID | Response time (p95) | Throughput | Availability | Data classification |
|---|---|---|---|---|
| API-ORD-001 | ≤ 800 ms | 30 rps | 99.9% | Confidential (personal data) |
| API-ORD-002 | ≤ 200 ms | 100 rps | 99.9% | Confidential (personal data) |

## 7. Change Management and Compatibility

| Change type | Example | Allowed in same major version |
|---|---|---|
| Additive | New optional field, new endpoint | Yes |
| Breaking | Remove field, change type, new required field | No — new major version |

- Run a contract diff tool in CI to detect breaking changes against the released OpenAPI file.
- Publish a changelog entry for each released version.

## 8. Open Issues

| No. | Issue | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Decide cursor encoding (opaque Base64) | Tech Lead | YYYY-MM-DD | Open |
