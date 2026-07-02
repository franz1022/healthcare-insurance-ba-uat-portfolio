# Case 02 — Business Requirements

## 1. Business Background

A fictional healthcare-operations portal allows authorised users to review and manage orders through separate working and historical views.

The portal contains current operational orders, pending-payment records and completed or historical records. As the order volume grows, old unpaid records can make the active queue difficult to use.

## 2. Business Problem

Previous-year unpaid orders remain visible in the active or pending-payment working queue even though they are no longer actionable in the current operating cycle.

This creates several risks:

- Current queues contain non-actionable records.
- Users may attempt to process outdated orders.
- Counts and exports may not match the intended operational view.
- Historical traceability may be lost if old records are removed completely.
- Button availability may not match order status.
- Status changes may not be reflected consistently across views.

## 3. Stakeholders

| Stakeholder | Responsibility |
|---|---|
| Operations User | Review, filter and manage current orders |
| Finance User | Review pending payment and payment outcomes |
| Customer Support | Investigate order-status and payment issues |
| Product / BA Team | Define order visibility and status rules |
| Development Team | Implement filtering, actions and status transitions |
| QA / UAT Tester | Validate business rules and regression behaviour |
| Order Management Portal | Display active, pending and historical records |
| Backend Service | Store order data and process status updates |

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| BR-201 | The portal shall display current actionable orders in the Active Orders view. |
| BR-202 | The Pending Payment view shall display current-year unpaid orders that remain actionable. |
| BR-203 | Previous-year unpaid orders shall not appear in the current Active Orders view. |
| BR-204 | Previous-year unpaid orders shall not appear in the current Pending Payment working queue. |
| BR-205 | Previous-year unpaid orders shall remain available in History Orders. |
| BR-206 | Order detail shall display the correct order ID, date, amount, status and member reference. |
| BR-207 | Action buttons shall be enabled or disabled according to the order status. |
| BR-208 | A valid current pending-payment order shall be able to proceed to checkout. |
| BR-209 | Successful payment shall update the order to a paid or completed status. |
| BR-210 | Failed payment shall retain a pending-payment status and display a clear message. |
| BR-211 | Status changes shall be reflected consistently across Active, Pending Payment and History views. |
| BR-212 | Export All Orders shall follow the same date and status rules as the selected portal view. |
| BR-213 | Search and filters shall return the correct order set without duplicate records. |
| BR-214 | Historical records shall remain accessible for audit without becoming actionable. |
| BR-215 | The system shall prevent duplicate payment or duplicate status updates for the same order action. |

## 5. Non-Functional Requirements

- Portal lists should load within an acceptable UAT response time.
- Export files should contain clear headers and stable data types.
- Order IDs must remain traceable across portal view, order detail and export.
- Error messages must support operations investigation.
- Historical records must be read-only where appropriate.
- Public portfolio materials must contain synthetic records only.

## 6. Assumptions

- The synthetic current operating year is 2026.
- Records dated before 2026 are treated as previous-year records.
- An unpaid order may have a status such as `Pending Payment`.
- A successfully paid order moves to `Paid` or `Completed`.
- Historical records remain searchable but cannot be processed again.
- Export behaviour follows the currently selected view and filters.

## 7. Key Risks

| Risk | Impact |
|---|---|
| Incorrect year filter | Valid current orders may disappear or old orders may remain actionable |
| UI and export use different rules | Users receive inconsistent order counts |
| Button-state logic is wrong | Users may perform invalid actions |
| Duplicate payment submission | Duplicate financial or operational records may be created |
| Status transition is delayed | The same order may appear in multiple working queues |
