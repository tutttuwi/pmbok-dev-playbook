# User Story: {{STORY_ID}} {{STORY_TITLE}}

[English](user-story.md) | [日本語](user-story.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-US-{{NNN}} |
| Version | 0.1 |
| Status | Draft / Ready / In Sprint / Done / Rejected |
| Author | |
| Reviewers | Developers |
| Approver | {{PRODUCT_OWNER}} |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

> 📝 **Guidance:** Most teams keep stories in a backlog tool rather than as files. Use this template as the field definition for the tool, or as a file for stories that need formal traceability (regulated or contract-bound scope). One story per file.

## 1. Story

> 📝 **Guidance:** Write from the user's point of view. The benefit ("so that") is mandatory; it lets the Product Owner order the backlog by value and lets the Developers find simpler solutions.

**As a** {{USER_ROLE}}, **I want** {{CAPABILITY}}, **so that** {{BENEFIT}}.

Example: As a restaurant buyer, I want to reorder from my previous orders, so that I can place my usual order in under one minute.

| Item | Value |
|---|---|
| Epic / feature | Example: EP-02 Reordering |
| Persona | P-01 Restaurant buyer |
| Priority (backlog order) | |
| Estimate (story points) | 5 |
| Target sprint | Sprint {{N}} |

## 2. Acceptance Criteria

> 📝 **Guidance:** Use Given/When/Then. Cover the main flow, at least one alternative or error flow, and the business rules. Each criterion should become at least one automated test. Avoid UI details that constrain the design unless they are requirements.

| ID | Scenario | Given | When | Then |
|---|---|---|---|---|
| AC-01 | Reorder from history | the buyer has at least one past order | they select "Reorder" on that order | a new cart is created with the same items and quantities, and items out of stock are flagged |
| AC-02 | Item discontinued | a past order contains a discontinued item | they select "Reorder" | the discontinued item is excluded and a message explains why |
| AC-03 | After cut-off | the current time is after the order cut-off | they submit the reordered cart | the delivery date shown is the next available delivery day |

```gherkin
Scenario: Reorder from history
  Given the buyer has at least one past order
  When they select "Reorder" on that order
  Then a new cart is created with the same items and quantities
  And items out of stock are flagged
```

## 3. Non-Functional Tags and Criteria

> 📝 **Guidance:** Set every tag that applies. A tag adds the matching story-level checks of the [Definition of Done](definition-of-done.md) and usually one or more acceptance criteria below. Reference NFR IDs from the [non-functional requirements](../../phases/02-requirements/templates/non-functional-requirements.md).

| Tag | Applies | Criterion | NFR ID |
|---|---|---|---|
| `perf` | Yes / No | Example: reorder screen p95 ≤ 2.0 s under normal load | NFR-PE-01 |
| `security` | Yes / No | Example: a buyer can reorder only their own company's orders (authorization check) | NFR-SE-05 |
| `a11y` | Yes / No | Example: WCAG 2.2 AA for the reorder button and cart | NFR-UX-02 |
| `ops` | Yes / No | Example: reorder failures are logged with correlation ID and counted on the dashboard | NFR-OP-01 |
| `data` | Yes / No | Example: no personal data added to logs | NFR-SE-02 |

## 4. Traceability

> 📝 **Guidance:** Keep traceability light but complete: requirement or product goal → story → tests → release. Update the [requirements traceability matrix](../../phases/02-requirements/templates/requirements-traceability-matrix.md) when the story is done.

| Item | Reference |
|---|---|
| Requirement ID(s) | FR-ORD-002 |
| Use case | UC-02 Reorder from history |
| Product goal | PG-01 |
| Design references | API specification section, ADR (if any) |
| Automated tests | Test class or test ID per acceptance criterion |
| Release | R1 |

## 5. Notes, Dependencies, and Open Questions

| Type | Description | Owner | Due |
|---|---|---|---|
| Dependency | Example: stock inquiry interface (IF-002) available in the test environment | Tech Lead | YYYY-MM-DD |
| Question | | | |

## 6. Done Record

| Item | Value |
|---|---|
| Pull request(s) | |
| DoD checked by | |
| Accepted by Product Owner on | YYYY-MM-DD |
| Shown at sprint review | Sprint {{N}} |
