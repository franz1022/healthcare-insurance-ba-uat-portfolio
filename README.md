# Healthcare Insurance BA, UAT & Data Validation Portfolio

A synthetic portfolio project demonstrating end-to-end business analysis, UAT testing, API validation and operational data reconciliation for a fictional healthcare and insurance service platform.

> All organisations, members, doctors, clinics, insurers, identifiers, fees, API examples, screenshots and test records in this repository are synthetic.

## Portfolio Objective

```text
Business Request
→ Requirement Analysis
→ Customer Journey / Workflow
→ User Story
→ Acceptance Criteria
→ Test Scenario / Test Case
→ UI / API / Data Validation
→ Defect and Clarification Log
→ Regression Testing
→ UAT Conclusion and Reporting
```

## Current Project Progress

| Workstream | Status | Progress |
|---|---:|---:|
| Project foundation and privacy controls | Complete | 100% |
| Case 01 — Member Healthcare Service Journey | Near complete | 90% |
| Case 02 — Order Management Regression Testing | Near complete | 90% |
| Case 03 — Operations Data Validation | Near complete | 85% |
| Python validation automation | Core engine complete | 90% |
| Streamlit dashboard | Core dashboard complete | 85% |
| Final GitHub polish and release | In progress | 20% |

**Estimated overall portfolio completion: 72%**

# Case Studies

## Case 01 — Member Healthcare Service Journey

### Customer Journey

![Case 01 Customer Journey](diagrams/case01_customer_journey_clean.png)

### Swimlane Diagram

![Case 01 Swimlane](diagrams/case01_member_service_swimlane_clean.png)

### Deliverables

- [Case overview](case_studies/case_01_member_health_service/overview.md)
- [Business requirements](case_studies/case_01_member_health_service/business_requirements.md)
- [User stories](case_studies/case_01_member_health_service/user_stories.md)
- [Acceptance criteria](case_studies/case_01_member_health_service/acceptance_criteria.md)
- [Test scenarios](case_studies/case_01_member_health_service/test_scenarios.md)
- [API validation checklist](case_studies/case_01_member_health_service/api_validation.md)
- [Regression summary](case_studies/case_01_member_health_service/regression_summary.md)
- [UAT workbook](reports/case01_uat_workbook.xlsx)

### Synthetic UAT Summary

| Metric | Result |
|---|---:|
| Total test cases | 18 |
| Passed | 15 |
| Failed | 2 |
| Blocked | 1 |
| Pass rate | 83.3% |

---

## Case 02 — Order Management Regression Testing

The main business change is a previous-year auto-hide rule:

```text
Previous-Year Unpaid Order
→ Hidden from Active Orders
→ Hidden from Pending Payment
→ Retained in History Orders
→ Read-Only for Audit
```

### Order Status & Auto-Hide Workflow

![Case 02 Order Status Workflow](diagrams/case02_order_status_workflow.png)

[Open SVG version](diagrams/case02_order_status_workflow.svg)

### Deliverables

- [Case overview](case_studies/case_02_order_management/overview.md)
- [Business requirements](case_studies/case_02_order_management/business_requirements.md)
- [User stories](case_studies/case_02_order_management/user_stories.md)
- [Acceptance criteria](case_studies/case_02_order_management/acceptance_criteria.md)
- [Order status logic](case_studies/case_02_order_management/order_status_logic.md)
- [Test scenarios](case_studies/case_02_order_management/test_scenarios.md)
- [Regression summary](case_studies/case_02_order_management/regression_summary.md)
- [UAT workbook](reports/case02_order_management_uat.xlsx)

### Synthetic UAT Summary

| Metric | Result |
|---|---:|
| Total test cases | 20 |
| Passed | 15 |
| Failed | 4 |
| Blocked | 1 |
| Pass rate | 75.0% |

### Key Findings

- Core auto-hide logic passed in Active Orders and Pending Payment.
- Historical checkout remained enabled.
- Duplicate payment processing was possible.
- One order appeared in two working queues.
- Pending-payment export did not apply the same year rule as the UI.

---

## Case 03 — Operations Data Validation

This case study demonstrates a reproducible Python and Excel validation workflow for synthetic healthcare operations data.

### Validation Workflow

![Case 03 Operations Validation Workflow](diagrams/case03_operations_validation_workflow.png)

[Open SVG version](diagrams/case03_operations_validation_workflow.svg)

### End-to-End Logic

```text
Synthetic Source Data
→ Detect Header Rows
→ Standardise Text, Dates and Numbers
→ Build Fee, Clinic and Doctor Lookups
→ Apply Payment, Account and Master-Field Rules
→ Classify Records as OK or Need Check
→ Generate Exception Detail
→ Export Excel Reports and Dashboard
```

### Phase 4 — Case 03
- [x] Synthetic data model
- [x] Synthetic input workbooks
- [x] Validation-rule catalogue
- [x] Python validation engine
- [x] Multi-sheet Excel reports
- [x] Workflow diagram
- [x] Automated unit tests
- [ ] Interactive Streamlit dashboard
- [ ] Final screenshots and presentation polish

### Synthetic Validation Result

| Metric | Result |
|---|---:|
| Payment records | 60 |
| OK records | 46 |
| Need Check records | 14 |
| Record pass rate | 76.7% |
| Exception items | 18 |
| Account-rule mismatches | 0 |
| Master-field mismatch or missing | 3 |
| Automated tests passed | 5 |

### Validation Coverage

- Duplicate record and voucher detection
- Clinic, doctor and insurer master-data matching
- Doctor-to-clinic relationship checking
- Agreed-fee comparison
- Payment-to-clinic reconciliation
- GM and non-GM rule validation
- Service-date and transaction-date checking
- Email and account-status validation
- Account outcome classification
- OCR and master-field normalisation
- Exception severity and review action
- Multi-sheet Excel reporting

### Skills Demonstrated

- Data-quality rule design
- Python and Pandas automation
- Excel report generation
- Master-data reconciliation
- Financial and agreed-fee validation
- Business-rule traceability
- Exception classification
- Automated unit testing
- Reproducible reporting

## Technology Stack

- Python
- Pandas
- OpenPyXL
- Streamlit
- Matplotlib
- Excel
- Markdown
- Git and GitHub
- Postman-style API validation

## Reproduce Diagrams

```powershell
.\.venv\Scripts\python.exe -m scripts.generate_case01_diagrams_clean
.\.venv\Scripts\python.exe -m scripts.generate_case02_order_workflow
```

## Privacy and Anonymisation

No real patient data, customer data, insurer data, production screenshots, endpoints, tokens, credentials, payment records or confidential company documents are included.

See [privacy statement](docs/privacy_statement.md).

## Roadmap

### Foundation
- [x] Repository structure
- [x] Scope and privacy statement
- [x] Role and contribution statement

### Case 01
- [x] Core BA and UAT deliverables
- [ ] Final screenshots and polish

### Case 02
- [x] Core regression deliverables
- [ ] Final screenshots and polish

### Case 03
- [ ] Synthetic datasets
- [ ] Validation rules
- [ ] Python automation
- [ ] Excel report
- [ ] Dashboard

### Final Release
- [ ] Final QA
- [ ] GitHub publishing
- [ ] Release notes

## Interactive Streamlit Dashboard

Case 03 includes an interactive Streamlit application that reads the
Python-generated validation report and turns it into a filterable review
workspace.

### Dashboard Features

- KPI overview for payment records, pass rate and exception volume
- Payment validation filters by insurer and validation status
- Exception filters by severity and exception type
- Insurer-level payment reconciliation summary
- Account-verification outcome review
- OCR and master-field comparison review
- CSV export of filtered records
- Optional upload of another compatible validation report

### Run Locally

```powershell
.\\.venv\\Scripts\\python.exe -m pip install -r dashboard\\requirements.txt
.\\.venv\\Scripts\\python.exe -m scripts.check_case03_dashboard
.\\.venv\\Scripts\\python.exe -m streamlit run dashboard\\app.py
```

Open:

```text
http://localhost:8501
```

### Dashboard Files

- [Streamlit application](dashboard/app.py)
- [Dashboard data loader](dashboard/data_loader.py)
- [Dashboard documentation](dashboard/README.md)
- [Dashboard requirements](dashboard/requirements.txt)
- [Dashboard data-source checker](scripts/check_case03_dashboard.py)
- [Dashboard automated tests](tests/test_case03_dashboard.py)

### Verified Dashboard Metrics

| Metric | Result |
|---|---:|
| Payment records | 60 |
| OK records | 46 |
| Need Check records | 14 |
| Pass rate | 76.7% |
| Exception items | 18 |
| High / Critical exceptions | 14 |
| Net fee difference | 150.00 |
| Account mismatches | 0 |
| Master-field issues | 3 |
| Case 03 automated tests | 9 passed |

### Dashboard Screenshots

#### Validation Overview

![Case 03 Dashboard Overview](docs/images/case03_dashboard_overview.png)

#### Payment Validation

![Case 03 Payment Validation](docs/images/case03_payment_validation.png)

#### Exception Detail

![Case 03 Exception Detail](docs/images/case03_exception_detail.png)
