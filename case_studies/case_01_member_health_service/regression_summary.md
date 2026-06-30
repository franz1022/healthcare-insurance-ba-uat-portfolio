# Case 01 — Regression Summary

## Purpose

The regression cycle confirms that changes to eligibility, result submission or portal behaviour do not break the end-to-end member-service journey.

## Regression Scope

- Purchase and member-account creation
- Member login
- QR-code display
- QR-code scan and member loading
- Service-selection order
- Eligibility success and failure handling
- Support review and retry
- Consultation gating
- API 2 result submission
- Usage-record update
- Member history

## Exit Criteria

Regression is considered complete when:

- All critical test cases pass.
- No open critical or high-severity defect blocks the main journey.
- Failed eligibility remains blocked from consultation.
- Successful API 2 processing updates exactly one usage record.
- The member can view the correct completed record.
- Evidence and test results are traceable to the relevant requirement.

## Initial Portfolio Status

The workbook contains synthetic execution examples to demonstrate UAT reporting. These results do not represent a real production system.
