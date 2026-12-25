# Network Design: AOMS — Aozora Online Order Management System (excerpt)

[English](03-network-design.md) | [日本語](03-network-design.ja.md)

> Filled-in example for the fictional AOMS project. Template: [network-design.md](../../phases/03-basic-design/templates/network-design.md).

| Item | Value |
|---|---|
| Document ID | AOMS-BD-005 |
| Version | 1.0 |
| Status | Approved |
| Author | Watanabe (Architect) |
| Reviewers | Yamamoto (Ops lead), Nakamura (Security lead) |
| Approver | Watanabe (Architect), Yamamoto (Ops lead), Nakamura (Security lead) |
| Last updated | 2027-06-18 |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2027-05-28 | Watanabe | Initial draft |
| 1.0 | 2027-06-18 | Watanabe | Baselined at G2 |

## 1. Introduction

### 1.1 Purpose and Scope

This document describes the production network of AOMS (fictional): the cloud network, the private line to the ERP, and the paths to customers and external services. The headquarters LAN already exists and is shown only as far as AOMS uses it. All addresses are private or documentation addresses.

### 1.2 Design Conditions

| Condition | Value | Source |
|---|---|---|
| Users | About 800 customer companies; 200 concurrent users at peak | NFR-PE-04 |
| Availability | No outage on a zone failure; an ERP outage does not stop order intake | NFR-RE-03 |
| Encryption | TLS 1.2+ in transit | NFR-SE-02 |
| Location | All data stored in Japan regions | NFR-EN-01 |

## 2. Network Diagrams

The diagrams are rendered with Cisco Network Sketcher from [aoms-production.sketch.txt](network/aoms-production.sketch.txt).

### 2.1 Connectivity (L1)

Cloud nodes are logical: lines and ports show connectivity, not cables. The edge, NAT, and private gateways are managed services that the cloud platform runs across zones, so each appears once.

[![L1 diagram: customers, the carrier API, the e-mail API, and the company SSO reach the AOMS cloud network over the Internet; the ERP at headquarters is connected through a private WAN](network/aoms-production.l1.svg)](network/aoms-production.l1.svg)

### 2.2 VLANs and Broadcast Domains (L2)

Omitted. The cloud platform hides layer 2, and AOMS adds no VLAN at headquarters.

### 2.3 Subnets and Routing (L3)

[![L3 diagram: the cloud network has edge, NAT, private gateway, application, and data subnets behind one virtual router; the private WAN connects it to the headquarters firewall and the ERP subnet](network/aoms-production.l3.svg)](network/aoms-production.l3.svg)

## 3. Address and Device Design

### 3.1 Subnets

| Subnet | Zone | Use |
|---|---|---|
| 203.0.113.8/29 | All | Public side of the edge (203.0.113.10) |
| 203.0.113.16/29 | All | Public side of NAT-GW (fixed address 203.0.113.18) |
| 10.20.0.0/24 | All | Edge (WAF and load balancer) |
| 10.20.1.0/24 | All | NAT gateway for outbound calls |
| 10.20.2.0/24 | All | Private gateway to headquarters |
| 10.20.10.0/24, 10.20.11.0/24 | a, c | Order API, workers, and batch containers |
| 10.20.20.0/24, 10.20.21.0/24 | a, c | Order database (primary in a, standby in c), cache, message queue |
| 172.16.0.0/30 | All | Private WAN, cloud side |
| 172.16.0.4/30 | Headquarters | Private WAN, headquarters side |
| 172.20.0.0/30 | Headquarters | Link between HQ-FW and HQ-L3SW (existing) |
| 172.20.10.0/24 | Headquarters | ERP (existing) |
| 172.20.20.0/24 | Headquarters | PCs of sales-admin staff and system administrators (existing; Staff-PC in the diagrams) |

### 3.2 Devices and Nodes

| Name | Role | Redundancy | Owner |
|---|---|---|---|
| Edge-WAF-LB | CDN for static assets, TLS termination, WAF, load balancing | Managed, multi-zone | AOMS operations |
| NAT-GW | Fixed source address for calls to external services | Managed, multi-zone | AOMS operations |
| Private-GW | Cloud end of the private WAN | Managed, multi-zone | AOMS operations |
| VPC-Router | Routing between the cloud subnets | Managed, multi-zone | AOMS operations |
| App-a, App-c | Containers in two zones | Active / active | AOMS operations |
| Data-a, Data-c | Data stores in two zones | Primary / standby | AOMS operations |
| HQ-FW, HQ-L3SW | Headquarters firewall and core switch (existing) | Active / standby pairs, each drawn as one node | IT Division |

Customer devices, external services, the ERP, and staff PCs are not listed because their owners manage them.

## 4. Communication Flows

Flows not listed here are denied.

| ID | Source | Destination | Protocol / port | Purpose | Interface |
|---|---|---|---|---|---|
| NF-01 | Customer-PC | Edge-WAF-LB | TCP 443 (HTTPS) | Customer screens and order API | - |
| NF-02 | Staff-PC | Edge-WAF-LB (through the Internet) | TCP 443 (HTTPS) | Exception order review by sales-admin staff; configuration by system administrators | - |
| NF-03 | Edge-WAF-LB | App-a, App-c | TCP 8443 (HTTPS) | Requests to the order API | - |
| NF-04 | App-a, App-c | Data-a, Data-c | TCP 5432, 6379, 5671 (TLS) | Database, cache, message queue | - |
| NF-05 | App-a, App-c | ERP (through Private-WAN) | TCP 443 (HTTPS) | Order registration, stock inquiry | IF-001, IF-002 |
| NF-06 | App-a, App-c | Carrier-API (through NAT-GW) | TCP 443 (HTTPS) | Shipment request and status | IF-003 |
| NF-07 | App-a, App-c | ERP (through Private-WAN) | TCP 22 (SFTP) | Batch BAT-001 fetches the customer master file | IF-004 |
| NF-08 | App-a, App-c | Mail-API (through NAT-GW) | TCP 443 (HTTPS) | Notifications | IF-005 |
| NF-09 | App-a, App-c | Company-SSO (through NAT-GW) | TCP 443 (HTTPS) | OIDC token and key retrieval | - |
| NF-10 | Staff-PC | Company-SSO (through the Internet) | TCP 443 (HTTPS) | Sign-in of sales-admin staff and system administrators (OIDC, MFA) | - |
| NF-11 | Staff-PC | Cloud console (through the Internet; not in the diagrams) | TCP 443 (HTTPS) | Administration by system administrators | - |

The carrier accepts calls only from registered addresses. NAT-GW therefore uses one fixed address (203.0.113.18), which is registered with the carrier before external integration testing and again for production.

## 5. Availability and Capacity

| Failure point | Effect | Countermeasure | Target / NFR |
|---|---|---|---|
| One cloud zone (App-a and Data-a, or App-c and Data-c) | Half of the containers and one data node are lost | Load balancer stops sending traffic to the zone; standby is promoted | NFR-RE-03 |
| Edge-WAF-LB, NAT-GW, Private-GW, VPC-Router, or the cloud Internet connection | No effect on AOMS after failover | Managed services that the cloud platform runs across zones | NFR-RE-03 |
| Customer line or Customer-RT | One customer company cannot place orders | Outside AOMS: the customer orders by phone | - |
| Private-WAN or ERP | Orders do not reach the ERP; stock inquiry fails | Accepted single line: orders wait in the queue ([ADR-001](03-adr-001-async-erp-integration.md)) and are delivered after recovery. Approved by Ito at G2 | NFR-RE-03 |
| HQ-FW, HQ-L3SW, or a cable at headquarters | One unit or path of the pair is lost; no effect on AOMS after failover | Existing active / standby pair. If both units fail, the effects of the Private-WAN and headquarters Internet line rows apply together | NFR-RE-03 |
| Company-SSO | Staff cannot sign in; exception orders and configuration changes wait. Customer orders are not affected | Accepted: the service is run by the IT Division for the whole company, and staff handle urgent orders by phone. Approved by Ito at G2 | NFR-RE-03 |
| Carrier-API or its path | Shipments are not requested | Retry from the queue | NFR-RE-03 |
| Mail-API or its path | Notifications are delayed; orders are not affected | Retry; the order status stays visible on the screen | NFR-RE-03 |
| Headquarters Internet line | Staff cannot open AOMS or sign in; exception orders and configuration changes wait. Customer orders are not affected | Existing pair of lines from two carriers, drawn as one. If both lines fail, the effect is the same as for Company-SSO | NFR-RE-03 |

| Link | Peak demand | Bandwidth | Headroom |
|---|---|---|---|
| Private-WAN | 2 Mbps (900 orders/hour burst and stock inquiries) | 50 Mbps | 25× |

## 6. Operation

| Item | Design |
|---|---|
| Monitoring | Private-WAN status, NAT-GW connection errors, WAF blocks; queue alerts cover delayed ERP delivery |
| Administrative access | Cloud console through company SSO with MFA (NF-10, NF-11); no inbound administration port |
| Change procedure | Change `aoms-production.sketch.txt`, render, and review the source and the diagrams together |

## 7. Open Issues

| ID | Issue | Owner | Due |
|---|---|---|---|
| OI-NW-01 | Firewall and allow-list requests for IF-001 to IF-004 to be raised with each counterpart | Watanabe | 2027-08-31 |

## 8. Approval

| Role | Name | Date |
|---|---|---|
| Architect | Watanabe | 2027-06-18 |
| Operations | Yamamoto | 2027-06-18 |
| Security | Nakamura | 2027-06-18 |
