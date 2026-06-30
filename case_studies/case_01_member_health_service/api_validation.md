# Case 01 — API Validation Checklist

## API 1 — Eligibility Request

Synthetic endpoint:

```text
POST https://api.example-healthcare.test/v1/eligibility/check
```

### Required Request Fields

| Field | Example | Validation |
|---|---|---|
| reference_id | REF-2026-0001 | Required and unique for the request |
| member_id | MEM-0001 | Must match the scanned QR-code member |
| plan_code | PLAN-A01 | Must be active |
| insurer_code | INS-001 | Must exist in reference data |
| clinic_id | CLINIC-001 | Must identify the logged-in clinic |
| doctor_id | DOC-001 | Must be valid for clinic and service |
| service_type | GP | Required |
| benefit_code | BEN-GP-01 | Must be valid for doctor and service |
| service_date | 2026-06-30 | Valid date format |

### Response Checks

- HTTP status is expected.
- Response reference ID matches request reference ID.
- Eligibility result is `eligible`, `ineligible` or `error`.
- Failure reason is present for unsuccessful outcomes.
- No consultation action is enabled for unsuccessful outcomes.

## API 2 — Consultation Result

Synthetic endpoint:

```text
POST https://api.example-healthcare.test/v1/consultation/result
```

### Required Request Fields

| Field | Example | Validation |
|---|---|---|
| reference_id | REF-2026-0001 | Must match API 1 journey |
| eligibility_id | ELG-0001 | Must represent successful eligibility |
| consultation_status | completed | Required |
| doctor_id | DOC-001 | Must match selected doctor |
| service_date | 2026-06-30 | Must match the service journey |
| result_summary | Synthetic consultation completed | Must not contain real medical data |

### Response Checks

- The response indicates successful processing.
- Exactly one usage record is created or updated.
- The usage record references the correct member and service.
- Duplicate submission is handled safely.
- The completed record becomes visible in member history.

## Portfolio Security Rules

- No real endpoint, token or credential is stored.
- No real patient or medical payload is used.
- All request and response examples are synthetic.
