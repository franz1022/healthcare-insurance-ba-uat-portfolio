# Case 01 — Business Requirements

## 1. Business Background

A fictional healthcare-service platform connects members, participating clinics, doctors, an internal backend and an external eligibility service.

The platform must support the member from plan purchase through clinic registration, eligibility checking, consultation and usage-history review.

## 2. Business Problem

The end-to-end process crosses multiple roles and systems. Without a clearly documented workflow, the following risks may occur:

- Member accounts are not created after successful purchase.
- QR codes are linked to the wrong member or plan.
- Clinic staff select invalid service combinations.
- Eligibility requests contain incomplete or incorrect fields.
- Consultation begins without valid eligibility.
- Usage records are missing, duplicated or updated too early.
- Failed eligibility cases cannot be traced or retried.

## 3. Stakeholders

| Stakeholder | Responsibility |
|---|---|
| Member | Purchase plan, log in, present QR code and view service history |
| Clinic Staff | Scan QR code, select service details and submit requests |
| Doctor | Provide consultation after eligibility succeeds |
| Operations Team | Review service records and support exception handling |
| Customer Support | Investigate failed or blocked member journeys |
| Member Portal | Authenticate members and display QR code and history |
| Clinic Portal | Support registration, selection and request submission |
| MCC Backend | Process API 1 and API 2 data and update records |
| External Eligibility API | Return eligibility success or failure |

## 4. In Scope

- Plan purchase and payment completion
- Member-account creation
- Member login
- Clinic-registration QR-code display
- Clinic QR-code scan
- Insurer, service type, doctor and benefit selection
- Eligibility request submission
- Eligibility result handling
- Doctor consultation
- Consultation-result submission
- Usage-record update
- Service-history viewing
- Failed eligibility review and retry

## 5. Out of Scope

- Real payment-gateway integration
- Real insurer or clinic master data
- Real patient or medical records
- Prescription and medication fulfilment
- Production authentication
- Real claims settlement
- Production API credentials
- Clinical decision-making

## 6. Functional Requirements

| ID | Requirement |
|---|---|
| BR-001 | The system shall create a member account only after successful plan payment. |
| BR-002 | The member shall be able to log in using an active member account. |
| BR-003 | The member portal shall display a QR code linked to the correct member and active plan. |
| BR-004 | Clinic staff shall be able to scan the QR code and load the member record. |
| BR-005 | Clinic staff shall select insurer, service type, doctor and benefit before submitting eligibility. |
| BR-006 | Doctor selection shall occur before benefit selection. |
| BR-007 | The clinic portal shall submit the eligibility request to the MCC backend. |
| BR-008 | The MCC backend shall send the required fields to the external eligibility service. |
| BR-009 | Consultation shall proceed only when the eligibility result is successful. |
| BR-010 | Failed eligibility cases shall be routed to support review and may be retried. |
| BR-011 | The consultation result shall be submitted after the doctor completes the service. |
| BR-012 | The MCC backend shall update the usage record after processing the consultation result. |
| BR-013 | The member shall be able to view the completed usage record in history. |

## 7. Non-Functional Requirements

- Test records must be traceable by synthetic reference ID.
- Sensitive member information must not appear in portfolio screenshots.
- Error messages must be clear enough for support investigation.
- Duplicate submission must not create duplicate usage records.
- Test evidence should record the execution date, environment and result.
- All public portfolio data must be synthetic.

## 8. Assumptions

- The member has internet access and a supported browser.
- The clinic user has a valid clinic-portal account.
- Insurer, service, doctor and benefit reference data are preconfigured.
- API 1 represents eligibility submission and result handling.
- API 2 represents consultation-result submission and usage-record update.

## 9. Dependencies and Risks

| Item | Type | Impact |
|---|---|---|
| Member-account service | Dependency | Login and QR-code access fail if account creation is delayed |
| Reference data | Dependency | Invalid doctor or benefit combinations block eligibility |
| External eligibility API | Dependency | Consultation cannot proceed if the service is unavailable |
| Incorrect field mapping | Risk | Eligibility may be rejected or linked to the wrong member |
| Duplicate result submission | Risk | Duplicate usage records may be created |
| Incomplete failure handling | Risk | Support cannot diagnose or retry the case |
