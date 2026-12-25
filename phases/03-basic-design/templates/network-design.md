# Network Design: {{SYSTEM_NAME}}

[English](network-design.md) | [日本語](network-design.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-BD-005 |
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

> 📝 **Guidance:** Describe the network the system runs on and the paths it uses to reach users and external systems. Trust boundaries and threats belong in the [threat model](../../10-security-test/templates/threat-model.md); application containers belong in the [basic design document](basic-design-document.md). If the system adds nothing to an existing network, keep only sections 4 and 5.

### 1.1 Purpose and Scope

{{PURPOSE_AND_SCOPE}}

### 1.2 Design Conditions

| Condition | Value | Source |
|---|---|---|
| Sites and users | 1 data center, 1 branch, 50 users | Requirements definition |
| Peak traffic | 20 Mbps inbound | NFR-PE-01 |
| Availability | A single line or device failure may stop the system; recovery within 4 hours | NFR-RE-04 |
| Encryption | TLS 1.2+ on every external path | NFR-SE-02 |

## 2. Network Diagrams

> 📝 **Guidance:** Draw network diagrams with [Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher). Copy [sample-network.sketch.txt](network/sample-network.sketch.txt), change it to your network, and render it as described in the [contributing guide](../../../CONTRIBUTING.md). Do not edit the SVG files by hand. Never put real public addresses or credentials in a public repository.

### 2.1 Physical Topology (L1)

Devices, ports, and cables. For a cloud network, show logical connectivity and say so.

[![L1 diagram: a branch connects through the Internet to a data center with a firewall, a layer 3 switch, two layer 2 switches, and three servers](network/sample-network.l1.svg)](network/sample-network.l1.svg)

### 2.2 VLANs and Broadcast Domains (L2)

> 📝 **Guidance:** Omit this diagram when the cloud platform hides layer 2.

[![L2 diagram: VLAN 10 and VLAN 20 reach the web and application servers through L2SW-1, and VLAN 30 reaches the database server through L2SW-2](network/sample-network.l2.svg)](network/sample-network.l2.svg)

### 2.3 Subnets and Routing (L3)

[![L3 diagram: subnets and host addresses from the branch router through the firewall to the web, application, and database subnets](network/sample-network.l3.svg)](network/sample-network.l3.svg)

## 3. Address and Device Design

### 3.1 Subnets

| Subnet | VLAN | Use | Gateway | Reserved for growth |
|---|---|---|---|---|
| 10.0.10.0/24 | 10 | Web servers | L3SW-1 | 200 addresses |
| 10.0.20.0/24 | 20 | Application servers | L3SW-1 | 200 addresses |
| 10.0.30.0/24 | 30 | Database servers | L3SW-1 | 200 addresses |
| 10.0.0.0/30 | - | Link between FW-1 and L3SW-1 | - | - |
| 203.0.113.0/29 | - | Data center Internet line | Internet | 3 addresses |
| 198.51.100.0/30 | - | Branch Internet line | Internet | - |
| 192.168.10.0/24 | - | Branch LAN | Branch-RT | 200 addresses |

Address translation: Branch-RT translates branch PCs to 198.51.100.2, and FW-1 translates 203.0.113.3 to Web-1 (10.0.10.11).

### 3.2 Devices and Nodes

| Name | Role | Redundancy | Owner |
|---|---|---|---|
| Branch-RT | Branch router, address translation | None (accepted in section 5) | {{TEAM}} |
| FW-1 | Firewall, Internet boundary, address translation | None (accepted in section 5) | {{TEAM}} |
| L3SW-1, L2SW-1, L2SW-2 | Routing between VLANs and server access | None (accepted in section 5) | {{TEAM}} |
| Web-1, App-1, DB-1 | Web, application, and database servers | None (accepted in section 5) | {{TEAM}} |

### 3.3 Name Resolution, Time, and Certificates

| Item | Design |
|---|---|
| DNS | {{DNS_ZONE_AND_RESOLVER}} |
| Time synchronization | {{NTP_SOURCE}} |
| Certificates | {{ISSUER_AND_RENEWAL}} |

## 4. Communication Flows

> 📝 **Guidance:** List every allowed flow and deny the rest. This table is the input for firewall requests and for the connectivity test in [external integration testing](../../08-external-integration-test/README.md).

| ID | Source | Destination | Protocol / port | Purpose | Interface |
|---|---|---|---|---|---|
| NF-01 | Branch-PC (as 198.51.100.2) | Web-1 (through 203.0.113.3) | TCP 443 (HTTPS) | User access | - |
| NF-02 | Web-1 | App-1 | TCP 8443 (HTTPS) | API call | - |
| NF-03 | App-1 | DB-1 | TCP 5432 (TLS) | Database access | - |

## 5. Availability and Capacity

> 📝 **Guidance:** Walk through each link and device and ask what happens when it fails. Every link and device in the diagrams of section 2, except user PCs, appears in this table. Record accepted single points of failure with a reason and an approver.

| Failure point | Effect | Countermeasure | Target / NFR |
|---|---|---|---|
| Branch Internet line | Branch cannot use the system | Accepted: the carrier restores the line within 4 hours under the service agreement. Approved by {{APPROVER}} | NFR-RE-04 |
| Branch-RT | Branch cannot use the system | Accepted: spare unit at the branch, replaced within 4 hours. Approved by {{APPROVER}} | NFR-RE-04 |
| Data center Internet line | All external access stops | Accepted: the carrier restores the line within 4 hours under the service agreement. Approved by {{APPROVER}} | NFR-RE-04 |
| FW-1 | All external access stops | Accepted: spare unit on site, replaced within 4 hours. Approved by {{APPROVER}} | NFR-RE-04 |
| L3SW-1, L2SW-1, L2SW-2 | The system stops | Accepted: spare unit on site, replaced within 4 hours. Approved by {{APPROVER}} | NFR-RE-04 |
| Cables at the branch and in the data center | The branch cannot use the system, or the system stops | Accepted: spare cables on site, replaced within 4 hours. Approved by {{APPROVER}} | NFR-RE-04 |
| Web-1, App-1, DB-1 | The system stops | Accepted: restored from backup to a spare server within 4 hours. Approved by {{APPROVER}} | NFR-RE-04 |

| Link | Peak demand | Bandwidth | Headroom |
|---|---|---|---|
| Branch Internet line | 20 Mbps | 100 Mbps | 5× |
| Data center Internet line | 20 Mbps | 100 Mbps | 5× |

## 6. Operation

| Item | Design |
|---|---|
| Monitoring | Link status, bandwidth use, firewall denies |
| Log retention | {{RETENTION}} |
| Administrative access | {{ACCESS_PATH_AND_AUTHENTICATION}} |
| Change procedure | Change the `.sketch.txt` source, render, and review the source and the diagrams in the same pull request |

## 7. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-NW-01 | | | YYYY-MM-DD |

## 8. Approval

| Role | Name | Date |
|---|---|---|
| Architect | | YYYY-MM-DD |
| Operations | | YYYY-MM-DD |
| Security | | YYYY-MM-DD |
