# Case 03 — Operations Data Validation

## Case Summary

This case study demonstrates how synthetic healthcare and insurance operations data can be validated through a reproducible Python and Excel workflow.

The case combines three common operational-control areas:

1. Payment and agreed-fee validation
2. Account and record verification
3. Source, OCR and master-field comparison

## End-to-End Validation Workflow

```text
Synthetic Source Data
→ Data Quality Checks
→ Master-Data Matching
→ Agreed-Fee Comparison
→ Business-Rule Validation
→ Exception Classification
→ Multi-Sheet Excel Report
→ Dashboard Summary
```

## Planned Deliverables

- Synthetic input workbook
- Data model and data dictionary
- Validation-rule catalogue
- Python validation engine
- Multi-sheet Excel validation report
- Exception summary
- Streamlit dashboard
- Reproducible test cases

## Validation Domains

### Payment Records

- Required-field checks
- Duplicate record and voucher checks
- Clinic, doctor and insurer reference matching
- Doctor-to-clinic relationship checking
- Agreed-fee matching
- Payment-to-clinic comparison
- GM and non-GM business rules
- Service-date and transaction-date consistency
- Email-format validation

### Account Verification

- Login failure
- Email not registered
- Male-account restriction
- Successful verification
- No matching information

### Master-Field Validation

- OCR output versus master field
- Text normalisation
- Date-format comparison
- Numeric comparison
- Missing-field detection
- Mismatch classification

## Synthetic Data Statement

All organisations, members, clinics, doctors, payments, accounts, identifiers and validation outcomes in this case study are synthetic.

## Operations Validation Workflow

![Case 03 Operations Validation Workflow](../../diagrams/case03_operations_validation_workflow.png)

[Open SVG version](../../diagrams/case03_operations_validation_workflow.svg)

## Validation Reports

- [Open formatted validation report](../../reports/case03_validation_report.xlsx)
- [Open Python-generated validation report](../../reports/case03_validation_report_generated.xlsx)

## Reproducible Scripts

- `scripts/generate_case03_synthetic_data.py`
- `scripts/validate_case03_operations.py`
- `scripts/generate_case03_validation_workflow.py`

## Automated Tests

Run the validation tests with:

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_case03_validation -v
```
