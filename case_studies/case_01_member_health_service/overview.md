# Case 01 — Member Healthcare Service Journey

## Case Summary

This case study demonstrates how a fictional healthcare-service requirement is translated into a traceable business-analysis and UAT workflow.

The member journey begins outside the member portal with plan purchase and payment. After the purchase succeeds, a member account is created. The member can then log in, display a clinic-registration QR code and present it at a participating clinic.

Clinic staff scan the QR code, select the insurer, service type, doctor and benefit, and submit the first eligibility request. If the result is successful, the doctor provides the consultation. The consultation result is then submitted through the second backend process, the usage record is updated and the member can view the completed record in history.

## Business Flow

```text
Buy Plan
→ Complete Payment
→ Create Member Account
→ Member Login
→ Display Clinic Registration QR Code
→ Clinic Scans QR Code
→ Select Insurer
→ Select Service Type
→ Select Doctor
→ Select Benefit
→ Submit Eligibility Request (API 1)
→ Doctor Consultation
→ Submit Consultation Result (API 2)
→ Update Usage Record
→ View History
```

Failure path:

```text
Eligibility Failed
→ Support Verification
→ Correct Data or Configuration
→ Retry Eligibility Request
```

## Portfolio Deliverables

- Business requirements
- Customer journey map
- Swimlane diagram
- User stories
- Acceptance criteria
- Test scenarios
- UAT test-case workbook
- Requirement traceability matrix
- API validation checklist
- Defect log
- Regression summary

## Diagrams

### Customer Journey

![Case 01 customer journey](../../diagrams/case01_customer_journey_clean.png)

[Open editable SVG](../../diagrams/case01_customer_journey_clean.svg)

### Swimlane Diagram

![Case 01 member service swimlane](../../diagrams/case01_member_service_swimlane_clean.png)

[Open editable SVG](../../diagrams/case01_member_service_swimlane_clean.svg)

## Key Business Controls

- A member account is created only after successful payment.
- Login is required before the clinic-registration QR code can be displayed.
- The QR code must be linked to the correct member and active plan.
- Clinic staff select doctor before benefit.
- Consultation begins only after a successful eligibility result.
- No usage record is created before the consultation result is processed.
- Failed eligibility cases are reviewed and retried rather than being treated as completed services.

## Synthetic Data Statement

All organisations, members, plans, clinics, doctors, fees, identifiers, API examples and test outcomes in this case study are synthetic.
