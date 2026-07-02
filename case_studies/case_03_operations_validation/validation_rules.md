# Case 03 — Validation Rule Catalogue

## Payment and Master-Data Rules

| Rule ID | Rule | Exception Type |
|---|---|---|
| P-001 | Record ID is required | Missing Record ID |
| P-002 | Record ID must be unique | Duplicate Record ID |
| P-003 | Voucher must be unique when populated | Duplicate Voucher |
| P-004 | Insurer code must exist in fee master | Invalid Insurer |
| P-005 | Clinic ID must exist and be active | Invalid Clinic |
| P-006 | Doctor ID must exist and be active | Invalid Doctor |
| P-007 | Doctor must belong to the selected clinic | Doctor-Clinic Mismatch |
| P-008 | Service type must match the doctor master | Service-Type Mismatch |
| P-009 | Agreed-fee combination must exist | Missing Agreed Fee |
| P-010 | Payment to clinic must equal agreed fee within 0.01 | Fee Mismatch |
| P-011 | Non-GM records require `Non_GM_Crosscheck = TRUE` | Non-GM Crosscheck Missing |
| P-012 | Service date cannot be after transaction date | Invalid Date Sequence |
| P-013 | Email must be populated and contain `@` | Invalid Email |
| P-014 | Account status must be Active, Inactive or Pending | Invalid Account Status |

## Account-Verification Rules

| Rule ID | Condition | Standard Outcome |
|---|---|---|
| A-001 | Login_Status = Failed | Unable to log in |
| A-002 | Registration_Status = Not Registered | Email not registered |
| A-003 | Gender = Male and account is restricted | Male account |
| A-004 | Login succeeds and record exists | Successful |
| A-005 | No account or record exists | No information |

## Master-Field Rules

| Rule ID | Data Type | Comparison |
|---|---|---|
| F-001 | Text | Trim spaces and compare case-insensitively |
| F-002 | Date | Convert to a standard date before comparison |
| F-003 | Numeric | Convert to number and compare within 0.01 |
| F-004 | Missing | Flag when OCR or master value is blank |
| F-005 | General | Classify as Match, Normalised Match, Mismatch or Missing |

## Final Row Classification

```text
No exceptions
→ OK

One or more exceptions
→ Need Check
```

A row may contain multiple exception reasons separated by semicolons.
