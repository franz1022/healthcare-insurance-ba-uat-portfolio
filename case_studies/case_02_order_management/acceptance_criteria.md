# Case 02 — Acceptance Criteria

## AC-201 — Active Orders Exclude Previous-Year Unpaid Records

**Given** a previous-year order has an unpaid status<br>
**When** an operations user opens Active Orders<br>
**Then** the order is not displayed in the active working queue

## AC-202 — Pending Payment Excludes Previous-Year Unpaid Records

**Given** a previous-year order has a Pending Payment status<br>
**When** the user opens the Pending Payment view<br>
**Then** the previous-year record is not displayed

## AC-203 — Current-Year Pending Payment Remains Visible

**Given** a current-year order has a Pending Payment status<br>
**When** the user opens Pending Payment<br>
**Then** the order is displayed and remains actionable

## AC-204 — Previous-Year Order Remains in History

**Given** a previous-year unpaid order exists<br>
**When** the user opens History Orders and applies the correct date filter<br>
**Then** the order is available for reference<br>
**And** processing actions are disabled

## AC-205 — Order Detail Is Correct

**Given** an order is visible in a portal list<br>
**When** the user opens Order Detail<br>
**Then** the displayed order ID, date, amount, status and reference fields match the list and stored data

## AC-206 — Button State Follows Status

**Given** an order has a defined status<br>
**When** the user opens the order detail page<br>
**Then** only actions permitted for that status are enabled

## AC-207 — Successful Checkout

**Given** a current actionable pending-payment order exists<br>
**When** the user completes checkout with valid synthetic payment data<br>
**Then** payment succeeds<br>
**And** the order status changes to Paid or Completed<br>
**And** the order is removed from Pending Payment

## AC-208 — Failed Checkout

**Given** a current pending-payment order exists<br>
**When** payment is declined<br>
**Then** a clear error message is displayed<br>
**And** the order remains Pending Payment<br>
**And** no duplicate order or payment record is created

## AC-209 — Cross-View Consistency

**Given** an order status has changed successfully<br>
**When** the user refreshes Active Orders, Pending Payment and History<br>
**Then** the order appears only in the view appropriate to its latest status

## AC-210 — Export Matches Portal View

**Given** the user has selected a view and applied filters<br>
**When** Export All Orders is triggered<br>
**Then** the export contains the same eligible order set<br>
**And** previous-year unpaid orders are excluded from current working-view exports

## AC-211 — Search and Filter Accuracy

**Given** multiple synthetic orders exist<br>
**When** the user searches by order ID or filters by status and date<br>
**Then** only matching records are returned<br>
**And** no duplicate row is displayed

## AC-212 — Duplicate Processing Prevention

**Given** a payment or status update has already succeeded<br>
**When** the same action is submitted again<br>
**Then** the system prevents a duplicate outcome<br>
**And** retains one final order record
