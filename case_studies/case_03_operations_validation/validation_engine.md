# Case 03 — Validation Engine

## Purpose

The validation engine converts a synthetic operations workbook into a traceable exception report.

## Input

```text
data/synthetic/case03_operations_input.xlsx
```

## Output

```text
reports/case03_validation_report_generated.xlsx
```

## Processing Steps

```text
Load all input sheets
→ Validate required fields and duplicates
→ Match clinic and doctor master data
→ Join agreed-fee combination
→ Apply GM / Non-GM rules
→ Validate dates, email and account status
→ Classify each payment record
→ Generate one row per exception
→ Validate account outcomes
→ Compare OCR and master fields
→ Export formatted Excel report
```

## Output Sheets

| Sheet | Purpose |
|---|---|
| Dashboard | KPI summary, charts and validation conclusion |
| Payment_Validation | One result row for every input payment record |
| Exception_Detail | One row for each failed validation rule |
| Payment_Summary | Aggregated results by insurer |
| Account_Result | Derived versus expected account outcome |
| Master_Field_Result | OCR and master-field comparison |
| Validation_Rules | Rule catalogue and severity |

## Expected Synthetic Results

- Payment records: 60
- OK records: 46
- Need Check records: 14
- Exception items: 18
- Account-rule mismatches: 0
- Master-field mismatch or missing results: 3

## Reproduce

```powershell
.\.venv\Scripts\python.exe -m scripts.validate_case03_operations
```

Run tests:

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_case03_validation -v
```
