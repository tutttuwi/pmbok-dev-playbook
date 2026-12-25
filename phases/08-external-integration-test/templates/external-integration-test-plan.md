# External Integration Test Plan

[English](external-integration-test-plan.md) | [日本語](external-integration-test-plan.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-EITP-001 |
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

This plan defines how {{SYSTEM_NAME}} is tested with external systems and subsystems, how the work is coordinated with each counterpart, and when the test is complete.

| Related document | ID / Link |
|---|---|
| Interface specification | {{PROJECT}}-IF-001 |
| Network design | {{PROJECT}}-BD-005 |
| Integration test report | {{PROJECT}}-ITR-001 |
| Communication plan | {{PROJECT}}-COM-001 |

## 2. Counterparts and Interfaces in Scope

> 📝 **Guidance:** One row per interface. Include direction, protocol, and the counterpart environment used. Mark interfaces that are out of scope and explain why (for example, covered by the vendor's certification).

| IF ID | Counterpart | Direction | Protocol / format | Frequency / volume | Counterpart environment | In scope |
|---|---|---|---|---|---|---|
| IF-EXT-001 | Payment provider {{PSP}} | Outbound | REST/JSON, mTLS | Online, 20 req/s peak | Sandbox | Yes |
| IF-EXT-002 | Core banking host | Inbound | SFTP, fixed-length, Shift_JIS | Daily 1 file, 200k records | Verification env | Yes |
| IF-EXT-003 | Identity provider | Outbound | OpenID Connect | Online | Staging tenant | Yes |

```mermaid
flowchart LR
    SYS["{{SYSTEM_NAME}}"]
    PSP["Payment provider (sandbox)"]
    HOST["Core banking host (verification)"]
    IDP["Identity provider (staging)"]
    SYS -- "REST / mTLS" --> PSP
    HOST -- "SFTP daily file" --> SYS
    SYS -- "OIDC" --> IDP
```

## 3. Counterpart Contacts and Coordination

| Counterpart | Contact (business) | Contact (technical) | Escalation | Meeting cadence | Channel |
|---|---|---|---|---|---|
| Payment provider | | | Account manager | Weekly | Shared ticket portal |
| Core banking host | | | Department manager | Twice weekly during test | Email + call |

## 4. Connection Schedule

> 📝 **Guidance:** Book counterpart slots early and reserve re-test slots. Show dependencies on network and certificate readiness.

```mermaid
gantt
    title External integration test schedule
    dateFormat YYYY-MM-DD
    section Preparation
    Firewall and DNS requests     :p1, 2026-02-02, 15d
    Certificates and API keys     :p2, 2026-02-02, 20d
    Connectivity test             :milestone, m1, after p2, 0d
    section Payment provider
    Normal flow                   :a1, after p2, 5d
    Error and timeout cases       :a2, after a1, 5d
    Re-test slot                  :a3, after a2, 3d
    section Core banking host
    File transfer slot 1          :b1, 2026-03-02, 3d
    File transfer slot 2 (re-test):b2, 2026-03-16, 3d
```

| Slot | Counterpart | Date / time | Purpose | Confirmed |
|---|---|---|---|---|
| S-01 | Core banking host | YYYY-MM-DD 10:00-17:00 | First file transfer | Yes / No |

## 5. Environments, Endpoints, and Security Setup

> 📝 **Guidance:** Never write secrets in this document. Refer to the vault path or ticket only.

| Item | IF-EXT-001 | IF-EXT-002 |
|---|---|---|
| Endpoint / host | `https://sandbox.example-psp.test/v2` | `sftp-verif.example-bank.test:22` |
| Source IP / allow list | 203.0.113.10/32 (request #FW-118) | 203.0.113.11/32 |
| Authentication | mTLS client cert + API key | SSH key |
| Certificate / key reference | vault: `eit/psp/client-cert` | vault: `eit/host/ssh` |
| Expiry date | YYYY-MM-DD | YYYY-MM-DD |
| Difference from production | Rate limit 10 req/s (prod 100) | Smaller record count |

## 6. Test Data Agreement

| Data | Our side | Counterpart side | Expected behavior | Agreed on |
|---|---|---|---|---|
| Test card 4000-0000-0000-0002 | Customer C-100 | Provider test card | Declined with code `card_declined` | YYYY-MM-DD |
| Account 001-1234567 | Member M-200 | Host test account | Present in daily file | YYYY-MM-DD |

## 7. Test Approach

| Category | Scope |
|---|---|
| Connectivity | Network path, TLS handshake, authentication |
| Specification conformance | Schema, mandatory fields, lengths, encoding, code tables |
| Normal flow | Representative business transactions per interface |
| Error responses | Every error code the counterpart can return |
| Timeout and retry | Caller timeout, retry count, back-off, circuit breaker |
| Idempotency and duplication | Same request resent; duplicate file delivered |
| Outage and recovery | Counterpart maintenance, partial file, resend procedure |

## 8. Defect Handling with Counterparts

- Shared defect list owned by: {{TEST_LEAD}}; counterpart mirror: {{COUNTERPART_LEAD}}.
- Ownership categories: our system / counterpart system / specification / environment.
- Specification defects are raised as change requests to both parties.

## 9. Entry and Exit Criteria

| Criterion | Definition |
|---|---|
| Entry | Internal integration exit met; connectivity test passed; test data agreed |
| Exit | All in-scope interfaces passed; no open Critical/High; joint sign-off per counterpart |

## 10. Risks

| ID | Risk | Response |
|---|---|---|
| R-EIT-01 | Counterpart slot cancelled | Pre-book re-test slot; escalate via account manager |
| R-EIT-02 | Certificate issuance delayed | Start request at plan approval; track weekly |
| R-EIT-03 | Sandbox behaves differently from production | Document differences; add production verification step to release plan |
