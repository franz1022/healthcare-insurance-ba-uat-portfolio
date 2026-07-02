# Case 02 — Test Scenarios

| Scenario ID | Module | Scenario | Priority |
|---|---|---|---|
| TS-201 | Active Orders | Current actionable order is displayed | High |
| TS-202 | Active Orders | Previous-year unpaid order is hidden | Critical |
| TS-203 | Pending Payment | Current-year pending-payment order is displayed | Critical |
| TS-204 | Pending Payment | Previous-year pending-payment order is hidden | Critical |
| TS-205 | History | Previous-year unpaid order remains searchable | Critical |
| TS-206 | History | Historical order is read-only | High |
| TS-207 | Order Detail | List and detail fields match | High |
| TS-208 | Button Logic | Button availability matches status | High |
| TS-209 | Checkout | Valid pending order completes payment | Critical |
| TS-210 | Checkout | Failed payment retains pending status | Critical |
| TS-211 | Checkout | Duplicate payment is prevented | Critical |
| TS-212 | Status Transition | Paid order leaves Pending Payment | High |
| TS-213 | Status Transition | Completed order appears in History | High |
| TS-214 | Cross-View | One order is not duplicated across working views | High |
| TS-215 | Search | Search by order ID returns one correct record | Medium |
| TS-216 | Filter | Date and status filters return correct records | High |
| TS-217 | Export | Active export matches active portal list | High |
| TS-218 | Export | Pending export excludes previous-year unpaid orders | Critical |
| TS-219 | Export | History export retains previous-year records | High |
| TS-220 | Regression | Auto-hide rule does not remove current valid orders | Critical |
