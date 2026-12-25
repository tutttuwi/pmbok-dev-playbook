# Threat Model

[English](threat-model.md) | [日本語](threat-model.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SEC-001 |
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

### 1.1 Scope

> 📝 **Guidance:** State which system, release, and components this model covers. A threat model is a living document: update it whenever the architecture, data flows, or external interfaces change.

- System: {{SYSTEM_NAME}}
- Release / version: {{RELEASE}}
- In scope: {{COMPONENTS}}
- Out of scope: {{OUT_OF_SCOPE}} (reason)

### 1.2 Related documents

| Document | ID / link |
|---|---|
| Non-functional requirements (security) | {{PROJECT}}-REQ-002 |
| Basic design document | {{PROJECT}}-BD-001 |
| Network design | {{PROJECT}}-BD-005 |
| Security test plan | {{PROJECT}}-SEC-002 |

## 2. System Overview

### 2.1 Assets

> 📝 **Guidance:** List what an attacker would want, and what the business must protect. Classify data using the organization's information classification.

| Asset ID | Asset | Classification | Security property most at stake (C/I/A) | Owner |
|---|---|---|---|---|
| AS-01 | Customer personal data (name, address, phone) | Confidential | C | Business owner |
| AS-02 | Order and payment status | Internal | I | Business owner |
| AS-03 | Administrator credentials | Secret | C, I | Ops |

### 2.2 Actors and entry points

| ID | Actor / entry point | Trust level | Authentication |
|---|---|---|---|
| EP-01 | Anonymous user via public web UI | Untrusted | None |
| EP-02 | Registered customer via web UI and mobile API | Authenticated | OIDC + MFA (optional) |
| EP-03 | Operator via admin console (VPN only) | Privileged | SSO + MFA |
| EP-04 | Partner system via REST API | Authenticated system | mTLS + OAuth 2.0 client credentials |

## 3. Data Flow Diagram

> 📝 **Guidance:** Draw external entities, processes, data stores, and data flows. Show trust boundaries as subgraphs. Number each flow so threats can reference it.

```mermaid
flowchart LR
    U["Customer (browser / app)"]
    P["Partner system"]
    subgraph TB1["Trust boundary: Internet to DMZ"]
        W["WAF / Load balancer"]
    end
    subgraph TB2["Trust boundary: Application zone"]
        A["Web / API application"]
        J["Batch job"]
    end
    subgraph TB3["Trust boundary: Data zone"]
        D[("Customer DB")]
        S[("Object storage")]
    end
    subgraph TB4["Trust boundary: Admin network"]
        O["Admin console"]
    end
    U -- "F1: HTTPS request" --> W
    P -- "F2: mTLS API call" --> W
    W -- "F3: forwarded request" --> A
    A -- "F4: SQL over TLS" --> D
    A -- "F5: file upload" --> S
    J -- "F6: nightly export" --> D
    O -- "F7: admin operation" --> A
```

### 3.1 Trust boundaries

| ID | Boundary | Controls at the boundary |
|---|---|---|
| TB1 | Internet to DMZ | TLS 1.2+, WAF, rate limiting |
| TB2 | DMZ to application zone | Network security group, authenticated session |
| TB3 | Application zone to data zone | DB credentials from secret manager, encryption at rest |
| TB4 | Admin network | VPN, SSO + MFA, privileged access logging |

## 4. Threat Identification (STRIDE)

> 📝 **Guidance:** Apply STRIDE to every element and flow that crosses a trust boundary. Rate risk with a simple likelihood x impact matrix (High / Medium / Low); CVSS is for confirmed vulnerabilities, not for threats. Each threat must map to at least one mitigation and one verification.

| STRIDE category | Property violated | Typical question |
|---|---|---|
| Spoofing | Authentication | Can someone pretend to be another user or system? |
| Tampering | Integrity | Can data in transit or at rest be modified? |
| Repudiation | Non-repudiation | Can a user deny an action because evidence is missing? |
| Information disclosure | Confidentiality | Can data leak to someone not authorized? |
| Denial of service | Availability | Can the service be made unavailable? |
| Elevation of privilege | Authorization | Can a user gain rights they should not have? |

| Threat ID | Element / flow | STRIDE | Threat description | Likelihood | Impact | Risk | Mitigation | Verification (test ID) |
|---|---|---|---|---|---|---|---|---|
| TH-01 | F1, A | S | Credential stuffing against the login endpoint | High | High | High | Rate limiting, MFA, breached-password check | ST-AUTH-01 |
| TH-02 | A, D | E | Customer accesses another customer's order by changing an ID (horizontal privilege escalation) | Medium | High | High | Object-level authorization on every request | ST-AUTHZ-03 |
| TH-03 | F7 | R | Operator changes customer data without an audit trail | Medium | Medium | Medium | Immutable audit log with user ID and timestamp | ST-LOG-02 |
| TH-04 | S | I | Uploaded files are publicly readable | Medium | High | High | Private bucket, signed URLs, malware scan | ST-CONF-05 |

## 5. Mitigation Plan

| Mitigation ID | Threat IDs | Control | Owner | Status | Target date |
|---|---|---|---|---|---|
| MT-01 | TH-01 | Introduce login rate limiting and MFA for customers | Tech lead | Planned | YYYY-MM-DD |
| MT-02 | TH-02 | Central authorization middleware with ownership check | Developers | Implemented | YYYY-MM-DD |

## 6. Assumptions and Residual Risks

> 📝 **Guidance:** Record assumptions the model depends on (e.g. "the cloud provider's hypervisor isolation is trusted"). Residual risks that are accepted must also appear in the risk register with an owner and expiry date.

| ID | Assumption / residual risk | Owner | Linked risk ID |
|---|---|---|---|
| AR-01 | Partner system protects its client credentials | Partner manager | RSK-012 |

## 7. Review and Approval

| Role | Name | Date | Result |
|---|---|---|---|
| Architect | | YYYY-MM-DD | |
| Security | | YYYY-MM-DD | |
