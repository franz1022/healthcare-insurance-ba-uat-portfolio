# Case 01 — Test Scenarios

| Scenario ID | Module | Scenario | Priority |
|---|---|---|---|
| TS-001 | Purchase | Successful plan purchase creates one member account | High |
| TS-002 | Purchase | Failed payment does not create a member account | High |
| TS-003 | Login | Active member logs in successfully | High |
| TS-004 | Login | Invalid credentials are rejected | Medium |
| TS-005 | QR Code | Correct QR code is displayed for the active plan | High |
| TS-006 | Clinic Registration | Clinic scans QR and loads the correct member | High |
| TS-007 | Service Selection | Doctor is selected before benefit | High |
| TS-008 | Service Selection | Invalid service combinations are blocked | High |
| TS-009 | Eligibility | API 1 returns successful eligibility | Critical |
| TS-010 | Eligibility | Failed eligibility is routed to support review | Critical |
| TS-011 | Eligibility | Corrected failed case can be retried | High |
| TS-012 | Consultation | Consultation is blocked before successful eligibility | Critical |
| TS-013 | Consultation | Doctor completes consultation after eligibility | High |
| TS-014 | Result Submission | API 2 updates one usage record | Critical |
| TS-015 | Result Submission | Duplicate API 2 submission does not duplicate the record | High |
| TS-016 | History | Member sees the correct completed usage record | High |
| TS-017 | History | Unfinished service is not shown as completed | High |
| TS-018 | Traceability | Record IDs link UI, API and history evidence | Medium |

## Coverage Approach

The UAT workbook maps each test case to:

- Business requirement
- User story
- Acceptance criterion
- Test scenario
- Expected result
- Actual result
- Status
- Defect ID
- Evidence reference
- Retest result
