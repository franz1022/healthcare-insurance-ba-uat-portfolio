# Case 03 Streamlit Dashboard

## Purpose

This dashboard presents the Python-generated Case 03 validation report as an
interactive portfolio application.

## Main Features

- KPI overview
- Payment status distribution
- Exception-type distribution
- Insurer-level payment summary
- Payment-record filters
- Severity and exception-type filters
- Account-verification results
- Master-field comparison results
- CSV downloads for filtered records
- Optional upload of another compatible validation report

## Default Data Source

```text
reports/case03_validation_report_generated.xlsx
```

The dashboard can also load an uploaded `.xlsx` report with the same sheet
structure.

## Run

From the repository root:

```powershell
.\.venv\Scripts\python.exe -m pip install -r dashboard\requirements.txt
.\.venv\Scripts\streamlit.exe run dashboard\app.py
```

Streamlit normally opens:

```text
http://localhost:8501
```

## Validate the Data Source First

```powershell
.\.venv\Scripts\python.exe -m scripts.check_case03_dashboard
```

## Dashboard Tabs

1. Overview
2. Payment Validation
3. Exceptions
4. Account Verification
5. Master Fields
6. About
