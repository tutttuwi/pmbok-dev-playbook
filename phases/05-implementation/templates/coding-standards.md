# Coding Standards: {{PROJECT}}

[English](coding-standards.md) | [日本語](coding-standards.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-IMP-001 |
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

## 1. Purpose and Scope

> 📝 **Guidance:** This document defines language-agnostic rules. Put language-specific rules in section 10. Anything a tool can check (formatting, import order, complexity limits) belongs in tool configuration, not in prose. Keep this document short enough that people actually read it.

| Item | Value |
|---|---|
| Applies to | All production code, test code, scripts, and infrastructure as code in {{REPOSITORY}} |
| Rule levels | **Must** = enforced in review or CI; **Should** = default, deviations explained in the PR |
| Exceptions | Approved by the Tech Lead and recorded as a code comment with a ticket ID |

## 2. General Principles

| ID | Rule | Level |
|---|---|---|
| CS-01 | Write code for the reader. Prefer clarity over cleverness. | Must |
| CS-02 | Keep functions small and focused (guideline: ≤ 50 lines, cyclomatic complexity ≤ 10). | Should |
| CS-03 | Keep files cohesive (guideline: ≤ 400 lines, hard limit 800). | Should |
| CS-04 | Avoid deep nesting (> 4 levels); use early returns. | Should |
| CS-05 | Do not duplicate logic; extract shared code when the same rule appears a third time. | Should |
| CS-06 | Prefer immutable data; do not mutate function arguments. | Should |
| CS-07 | No magic numbers or strings; use named constants or configuration. | Must |
| CS-08 | Remove dead code and commented-out code; version control keeps the history. | Must |

## 3. Naming

| Element | Convention | Example |
|---|---|---|
| Variables and functions | Descriptive, verb for functions | `calculateTax`, `orderTotal` |
| Booleans | `is`, `has`, `can`, `should` prefix | `isActive`, `hasPermission` |
| Classes and types | Noun, PascalCase | `OrderRepository` |
| Constants | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT` |
| Test names | Describe behavior and condition | `returns 402 when payment is declined` |

- Use domain terms from the glossary consistently; do not invent synonyms.
- Avoid abbreviations except widely known ones (`id`, `url`, `http`).

## 4. Comments and Documentation

- Comments explain **why**, not what. The code explains what.
- Public APIs (modules, exported functions) have documentation comments describing parameters, return values, and errors.
- `TODO` comments include a ticket ID: `TODO(PROJ-123): remove after migration`.

## 5. Error Handling

| ID | Rule | Level |
|---|---|---|
| CS-20 | Never swallow exceptions or errors silently. Handle, wrap with context, or propagate. | Must |
| CS-21 | Use the error codes defined in the detailed design; do not invent ad hoc codes. | Must |
| CS-22 | Validate inputs at system boundaries and fail fast with a clear message. | Must |
| CS-23 | Release resources deterministically (try-with-resources, `defer`, `using`, context managers). | Must |
| CS-24 | Retries use bounded attempts with exponential backoff and jitter; only for idempotent operations. | Must |
| CS-25 | User-facing messages contain no stack traces, SQL, or internal identifiers. | Must |

## 6. Logging

| Level | Use for | Example |
|---|---|---|
| ERROR | Failure requiring action | Payment gateway unreachable after retries |
| WARN | Unexpected but handled | Fallback to cache |
| INFO | Business-relevant events | Order confirmed (orderId) |
| DEBUG | Diagnostic detail, off in production | Request mapping details |

- Use structured logs (JSON) with timestamp, level, service, correlation ID, and message.
- **Never log** passwords, tokens, session IDs, card numbers, or full personal data. Mask where needed.
- Log once at the boundary where the error is handled, not at every layer.

## 7. Security Coding (based on OWASP)

> 📝 **Guidance:** Map these rules to OWASP Top 10 categories and, where required, to OWASP ASVS levels. Security-sensitive changes require a reviewer with security training.

| ID | Rule | OWASP Top 10 reference | Level |
|---|---|---|---|
| CS-40 | Use parameterized queries or an ORM; never build SQL by string concatenation. | Injection | Must |
| CS-41 | Encode output for its context (HTML, attribute, JavaScript, URL); use framework auto-escaping. | Injection (XSS) | Must |
| CS-42 | Enforce authorization on the server for every request and every object accessed. | Broken Access Control | Must |
| CS-43 | Do not hard-code secrets; read them from a secret manager or environment at runtime. | Cryptographic Failures / Security Misconfiguration | Must |
| CS-44 | Use vetted libraries for cryptography and password hashing (for example Argon2, bcrypt); no custom crypto. | Cryptographic Failures | Must |
| CS-45 | Validate and canonicalize file paths and URLs; block requests to internal addresses where user input defines a URL. | SSRF / Path traversal | Must |
| CS-46 | Protect state-changing requests against CSRF and set secure cookie attributes. | Broken Access Control | Must |
| CS-47 | Pin dependency versions and keep them free of known Critical/High vulnerabilities. | Vulnerable and Outdated Components | Must |
| CS-48 | Do not deserialize untrusted data into arbitrary types. | Software and Data Integrity Failures | Must |
| CS-49 | Log security events (login failures, permission denials) without sensitive values. | Security Logging and Monitoring Failures | Should |

## 8. Testing Rules

- Every new behavior and every bug fix comes with unit tests (see [Phase 06](../../06-unit-test/README.md)).
- Tests are deterministic: no dependence on current time, random values, or execution order without control.
- Use the Arrange-Act-Assert structure and one logical assertion per test.

## 9. Tooling and Enforcement

| Check | Tool (example) | When | Blocking |
|---|---|---|---|
| Formatting | {{FORMATTER}} | Pre-commit, CI | Yes |
| Lint | {{LINTER}} | Pre-commit, CI | Yes |
| Static analysis (SAST) | {{SAST_TOOL}} | CI | Critical/High |
| Dependency scan (SCA) | {{SCA_TOOL}} | CI, daily | Critical/High |
| Secret scan | {{SECRET_SCANNER}} | Pre-commit, CI | Yes |
| Coverage | {{COVERAGE_TOOL}} | CI | Below threshold |

## 10. Language-Specific Rules

> 📝 **Guidance:** Add one subsection per language used in the project. Refer to a widely adopted community style guide and list only your deviations and additions.

### 10.1 {{LANGUAGE_1}}

| Item | Rule |
|---|---|
| Base style guide | {{STYLE_GUIDE}} |
| Version | {{LANGUAGE_VERSION}} |
| Formatter / linter config | `{{CONFIG_FILE}}` |
| Project-specific rules | {{RULES}} |

### 10.2 {{LANGUAGE_2}}

| Item | Rule |
|---|---|
| Base style guide | {{STYLE_GUIDE}} |
| Version | {{LANGUAGE_VERSION}} |
| Formatter / linter config | `{{CONFIG_FILE}}` |
| Project-specific rules | {{RULES}} |

### 10.3 SQL

| Item | Rule |
|---|---|
| Keywords | Upper case (`SELECT`, `WHERE`) |
| `SELECT *` | Not allowed in application code |
| Migrations | Follow the physical database design migration strategy |
