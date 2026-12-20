# System Test Scenario

[English](system-test-scenario.md) | [日本語](system-test-scenario.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-SIT-002 |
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

## 1. Scenario Catalog

> 📝 **Guidance:** List all scenarios here, then detail each one in section 3 (functional) or section 4 (non-functional / operational). One scenario = one business outcome that a business user would recognize. Link every scenario to requirement IDs so the traceability matrix can be updated.

| Scenario ID | Title | Business area | Requirement IDs | Type | Priority | Cycle | Tester |
|---|---|---|---|---|---|---|---|
| SIT-SC-001 | Standard order shipped and invoiced | Order to cash | FR-012, FR-020, FR-041 | Functional | High | 1 | |
| SIT-SC-014 | Month-end closing with partial shipments | Closing | FR-055, FR-056 | Functional / calendar | High | 2 | |
| SIT-NF-003 | Database primary failure during online hours | Availability | NFR-A-03 | Non-functional | High | 2 | |
| SIT-MG-002 | Business transactions on migrated open orders | Migration | MIG-07 | Migration | High | 3 | |

## 2. Common Preconditions

- Environment: SIT, build {{BUILD_ID}} deployed and smoke test passed.
- System date: as specified per scenario (see calendar plan in the test plan).
- Test users: sales clerk (`sit_sales01`), warehouse operator (`sit_wh01`), accountant (`sit_acc01`), approver (`sit_mgr01`).
- External systems: logistics partner test environment available; payment gateway in sandbox mode.

## 3. Functional Scenario Detail

### 3.1 SIT-SC-001: Standard order shipped and invoiced

| Item | Value |
|---|---|
| Objective | Confirm that a standard order flows from entry to invoice across order, inventory, logistics, and billing |
| Preconditions | Customer C-1001 and product P-2001 exist; stock of P-2001 ≥ 10 |
| System date | YYYY-03-28 |
| Test data | Order: C-1001, P-2001 x 5 |

```mermaid
sequenceDiagram
    actor Clerk as Sales clerk
    participant ORD as Order system
    participant INV as Inventory
    participant LOG as Logistics partner
    participant BIL as Billing
    Clerk->>ORD: Enter order
    ORD->>INV: Allocate stock
    INV-->>ORD: Allocated
    ORD->>LOG: Shipping instruction (nightly batch)
    LOG-->>ORD: Shipment confirmation
    ORD->>BIL: Create invoice
```

| Step | Actor | Action | Expected result | Data checkpoint | Result | Evidence | Defect ID |
|---|---|---|---|---|---|---|---|
| 1 | Sales clerk | Enter order for C-1001, P-2001 x 5 | Order number issued; status "Received" | `orders.status = RECEIVED` | | | |
| 2 | System | Stock allocation (online) | Status "Allocated"; available stock reduced by 5 | Inventory available qty -5 | | | |
| 3 | Ops | Run nightly shipping instruction batch | File sent to logistics partner with the order | Record count in file = allocated orders | | | |
| 4 | Logistics partner | Return shipment confirmation | Status "Shipped"; shipment date set | `orders.shipped_at` not null | | | |
| 5 | Accountant | Open invoice list for the next day | Invoice created with correct amount and tax | Amount = unit price x 5 + tax | | | |

> 📝 **Guidance:** Expected results must be specific (values, statuses, counts). "Works correctly" is not an expected result. Capture evidence (screenshot, query result, log extract) with the scenario ID in the file name.

## 4. Non-Functional and Operational Scenario Detail

### 4.1 SIT-NF-003: Database primary failure during online hours

| Item | Value |
|---|---|
| Objective | Confirm automatic failover and that RTO ≤ 5 minutes and RPO = 0 are met |
| Requirement | NFR-A-03 |
| Preconditions | Online transactions running at normal load (load tool or scripted users); monitoring active |
| Executed by | Ops with DBA; tester observes business impact |

```mermaid
stateDiagram-v2
    [*] --> Normal
    Normal --> PrimaryDown: Stop primary DB
    PrimaryDown --> FailingOver: Health check detects failure
    FailingOver --> Recovered: Standby promoted
    Recovered --> Normal: Rebuild new standby
```

| Step | Action | Expected result | Measured value | Result |
|---|---|---|---|---|
| 1 | Record baseline transaction count and latest committed order ID | Baseline captured | | |
| 2 | Stop the primary DB instance (per runbook OPS-RB-021) | Monitoring raises a critical alert within 1 minute | | |
| 3 | Observe failover | Standby promoted automatically; application reconnects | Failover time: | |
| 4 | Verify business continuity | New orders can be entered; in-flight transactions either committed or cleanly rolled back | | |
| 5 | Verify data | Latest committed order ID before failure exists after failover (RPO = 0) | | |
| 6 | Restore redundancy per runbook | New standby in sync; alert cleared | | |

### 4.2 Other non-functional scenario types

| Type | Key checks |
|---|---|
| Backup and restore | Restore to a separate instance; verify record counts and a sample of business data; measure time against RTO |
| Batch window | Run full nightly job net with production-scale data; record start, end, and critical path; test rerun after forced failure |
| Operations procedures | Ops executes runbook as written; record every step that was unclear or wrong |

## 5. Migration Verification Scenario Detail

### 5.1 SIT-MG-002: Business transactions on migrated open orders

| Step | Action | Expected result | Result |
|---|---|---|---|
| 1 | Compare record counts and amount totals of open orders between source extract and target | Counts equal; totals match within tolerance 0 | |
| 2 | Select 20 sample migrated open orders across customer types | Sample covers all order types and statuses | |
| 3 | Ship and invoice the sample orders using the standard flow | All complete without error; invoice amounts match source | |
| 4 | Cancel 5 sample orders | Stock and credit limits restored correctly | |

## 6. Execution Summary

| Scenario ID | Planned date | Executed date | Result (Pass / Fail / Blocked / Not run) | Defect IDs | Retest date |
|---|---|---|---|---|---|
| SIT-SC-001 | YYYY-MM-DD | | | | |
