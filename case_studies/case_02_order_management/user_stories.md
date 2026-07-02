# Case 02 — User Stories

## US-201 — Review Current Active Orders

**As an** operations user,<br>
**I want to** view only current actionable orders,<br>
**so that** I can focus on records that require work.

Related requirements: BR-201, BR-203

## US-202 — Review Current Pending Payments

**As a** finance or operations user,<br>
**I want to** see current-year unpaid orders that can still be processed,<br>
**so that** I can complete valid payment actions.

Related requirements: BR-202, BR-204

## US-203 — Retain Previous-Year Records in History

**As an** audit or operations user,<br>
**I want to** access previous-year unpaid orders in History,<br>
**so that** the records remain traceable without appearing in the current working queue.

Related requirements: BR-205, BR-214

## US-204 — Review Order Detail

**As an** operations user,<br>
**I want to** open an order and review its details,<br>
**so that** I can confirm the order before taking action.

Related requirements: BR-206

## US-205 — Use Status-Appropriate Actions

**As an** operations user,<br>
**I want to** see only actions permitted for the current order status,<br>
**so that** I do not perform an invalid operation.

Related requirements: BR-207

## US-206 — Complete Payment

**As an** authorised user,<br>
**I want to** complete payment for a valid pending order,<br>
**so that** the order can move to a paid or completed state.

Related requirements: BR-208, BR-209

## US-207 — Handle Payment Failure

**As an** authorised user,<br>
**I want to** receive a clear message when payment fails,<br>
**so that** I can retry or investigate without losing the order.

Related requirements: BR-210

## US-208 — Verify Cross-View Status

**As an** operations user,<br>
**I want to** see the updated status consistently across portal views,<br>
**so that** the working queues remain accurate.

Related requirements: BR-211

## US-209 — Export the Correct Order Set

**As an** operations user,<br>
**I want to** export orders based on the selected view and filters,<br>
**so that** the downloaded file matches what I am reviewing.

Related requirements: BR-212, BR-213

## US-210 — Prevent Duplicate Processing

**As a** finance or operations user,<br>
**I want to** prevent duplicate payment or status processing,<br>
**so that** one order action creates only one valid outcome.

Related requirements: BR-215
