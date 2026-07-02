# Case 02 — Order Management Regression Testing

## Case Summary

This case study demonstrates how a fictional operations portal manages current orders, pending-payment orders, completed orders and historical records.

The main business change is an auto-hide rule for previous-year unpaid orders. These records should no longer appear in the active working queue, but they must remain accessible in the appropriate historical view for audit and reference purposes.

The case also validates order-detail access, action-button behaviour, checkout and payment flows, status transitions and export consistency.

## Main Business Flow

```text
Open Order Management
→ Select Order View
→ Apply Status and Date Rules
→ Open Order Detail
→ Perform Available Action
→ Update Order Status
→ Verify History
→ Export Orders
```

## Core Change

```text
Previous-Year Unpaid Order
→ Hidden from Active / Pending-Payment Working Queue
→ Retained in Historical Records
→ Still Available for Audit and Export
```

## Portfolio Deliverables

- Business requirements
- Order-status logic
- User stories
- Acceptance criteria
- Test scenarios
- UAT test-case workbook
- Requirement Traceability Matrix
- Defect log
- Regression matrix
- UAT release recommendation

## Main Modules

- Active Orders
- Pending Payment
- History Orders
- Order Detail
- Checkout and Payment
- Status Transition
- Export All Orders
- Previous-Year Auto-Hide Rule

## Synthetic Data Statement

All organisations, users, order records, dates, amounts, identifiers and UAT results in this case study are synthetic.

## Order Status Workflow

![Case 02 Order Status Workflow](../../diagrams/case02_order_status_workflow.png)

[Open SVG version](../../diagrams/case02_order_status_workflow.svg)

## UAT Workbook

[Open Case 02 UAT workbook](../../reports/case02_order_management_uat.xlsx)

