# Implementation Review Checklist (Code Review)

[English](review-checklist.md) | [日本語](review-checklist.ja.md)

Use this checklist when reviewing pull requests. Reviewers do not need to fill in every row for every PR: apply the categories relevant to the change, and use the full table for formal code inspections of critical modules. Items enforced by CI (formatting, lint) are only confirmed, not re-reviewed by hand. See the [review process](../../../docs/review-process.md) and the [coding standards](../templates/coding-standards.md).

## 1. Pull Request Hygiene

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-01 | The PR is linked to a ticket and its description explains what changed and why. | Must | | |
| IMP-02 | The PR is small and focused on one purpose (guideline ≤ 400 changed lines). | Should | | |
| IMP-03 | All required CI checks pass (build, tests, coverage, lint, SAST, SCA, secret scan). | Must | | |
| IMP-04 | No unrelated changes, debug code, commented-out code, or leftover `TODO` without a ticket. | Must | | |

## 2. Correctness

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-05 | The code implements the behavior in the detailed design and the acceptance criteria. | Must | | |
| IMP-06 | Boundary conditions are handled (empty, null, zero, maximum, off-by-one). | Must | | |
| IMP-07 | Calculations follow the specified precision and rounding, and money uses exact numeric types. | Must | | |
| IMP-08 | Date and time handling uses explicit time zones and an injectable clock. | Should | | |
| IMP-09 | Concurrent access is safe (locking, transactions, no shared mutable state without protection). | Must | | |
| IMP-10 | Transactions have correct boundaries and roll back on failure. | Must | | |

## 3. Error Handling and Logging

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-11 | No exceptions or errors are swallowed; each is handled, wrapped with context, or propagated. | Must | | |
| IMP-12 | Error codes and messages match the design; user-facing errors reveal no internal details. | Must | | |
| IMP-13 | External calls have timeouts; retries are bounded and only on idempotent operations. | Must | | |
| IMP-14 | Resources (connections, files, streams) are always released. | Must | | |
| IMP-15 | Logs are structured, use the right level, include a correlation ID, and contain no secrets or personal data. | Must | | |

## 4. Security

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-16 | All external input is validated (type, length, format, range) at the boundary. | Must | | |
| IMP-17 | Database access uses parameterized queries or an ORM; no string-built SQL or commands. | Must | | |
| IMP-18 | Output is encoded for its context to prevent XSS. | Must | | |
| IMP-19 | Authorization is checked server-side for each operation and each object accessed. | Must | | |
| IMP-20 | No secrets, keys, or credentials are hard-coded or committed. | Must | | |
| IMP-21 | Cryptography and password hashing use approved libraries and algorithms. | Must | | |
| IMP-22 | New or updated dependencies are necessary, maintained, license-compatible, and free of known Critical/High vulnerabilities. | Must | | |
| IMP-23 | File paths, redirects, and outbound URLs built from input are validated (no path traversal, open redirect, or SSRF). | Must | | |

## 5. Design and Maintainability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-24 | The change respects the layering and module dependency rules. | Must | | |
| IMP-25 | Names are clear and consistent with the domain glossary. | Should | | |
| IMP-26 | Functions and classes are small and cohesive; nesting depth and complexity are within limits. | Should | | |
| IMP-27 | No duplicated logic; existing shared components are reused. | Should | | |
| IMP-28 | No magic numbers or hard-coded environment values; configuration is externalized. | Must | | |
| IMP-29 | Comments explain why, and public interfaces are documented. | Should | | |

## 6. Tests

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-30 | New and changed behavior is covered by unit tests, including error and boundary cases. | Must | | |
| IMP-31 | Bug fixes include a test that fails without the fix. | Must | | |
| IMP-32 | Tests are deterministic, independent, and readable (Arrange-Act-Assert, descriptive names). | Should | | |
| IMP-33 | Coverage of changed code meets the threshold, and assertions verify outcomes (not just execution). | Must | | |

## 7. Performance and Operability

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-34 | No N+1 queries, unbounded queries, or loading of large result sets into memory. | Must | | |
| IMP-35 | Pagination and limits are applied to list operations. | Should | | |
| IMP-36 | Expensive operations are cached or made asynchronous where the design requires it. | Should | | |
| IMP-37 | Metrics, health checks, or feature flags needed for operation are in place. | Should | | |

## 8. Data and Compatibility

| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| IMP-38 | Database migrations are backward compatible with the currently running version (expand and contract). | Must | | |
| IMP-39 | API changes are backward compatible, or a new version is introduced and documented in OpenAPI. | Must | | |
| IMP-40 | Design documents, OpenAPI, and runbooks are updated when behavior changes. | Should | | |

## Review Record

| Item | Value |
|---|---|
| Review date | YYYY-MM-DD |
| Review type | Pull request review / Code inspection |
| Reviewers | |
| Scope (PR number, modules, commit) | |
| Lines reviewed | |
| Defects — Critical / High / Medium / Low | 0 / 0 / 0 / 0 |
| Decision | Approved / Approved with comments / Changes requested |
| Follow-up tickets | |
