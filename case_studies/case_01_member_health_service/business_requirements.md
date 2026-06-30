# Case 01 — Business Requirements

## Business Background

A fictional healthcare service platform allows a member to purchase a plan, receive a member account, log in, display a clinic registration QR code and use the service at a participating clinic.

## Business Problem

The current process requires a clearly defined end-to-end flow across the member, clinic staff, portals, backend services and external eligibility service.

## Main Stakeholders

- Member
- Clinic staff
- Doctor
- Operations team
- Customer support team
- Platform backend
- External eligibility service

## High-Level Scope

1. Plan purchase
2. Member-account creation
3. Member login
4. QR-code display
5. Clinic registration
6. Insurer, service, doctor and benefit selection
7. Eligibility validation
8. Doctor consultation
9. Usage-record update
10. History viewing

## Initial Business Rules

- A member account is created only after a successful plan purchase.
- The member must log in before opening the clinic registration QR code.
- Clinic staff must scan the member QR code before starting eligibility validation.
- The doctor is selected before the benefit is selected.
- Consultation proceeds only after eligibility succeeds.
- The final usage record is available after the service result is processed.
- Failed eligibility cases require support review or retry.
