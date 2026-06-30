# Healthcare Insurance BA, UAT & Data Validation Portfolio

A synthetic portfolio project that demonstrates an end-to-end workflow across business analysis, customer journey design, UAT testing, API validation and operational data reconciliation for a fictional healthcare and insurance service platform.

> All organisations, members, doctors, clinics, insurers, identifiers, fees, API examples, screenshots and test records in this repository are synthetic. No confidential company, patient, customer or production-system data is included.

---

## Portfolio Objective

This repository demonstrates how a business request can be translated into a complete and traceable delivery workflow:

```text
Business Request
    ↓
Requirement Analysis
    ↓
Customer Journey / Swimlane
    ↓
User Story
    ↓
Acceptance Criteria
    ↓
Test Scenario / Test Case
    ↓
UI / API / Data Validation
    ↓
Defect and Clarification Log
    ↓
Regression Testing
    ↓
UAT Conclusion and Reporting
```

## Current Project Progress

| Workstream | Status | Progress |
|---|---:|---:|
| Project foundation and privacy controls | Complete | 100% |
| Case 01 — Member Healthcare Service Journey | Near complete | 85% |
| Case 02 — Order Management Regression Testing | Planned | 10% |
| Case 03 — Operations Data Validation | Planned | 10% |
| Python validation automation | Not started | 0% |
| Streamlit dashboard | Not started | 0% |
| Final GitHub polish and release | Not started | 0% |

**Estimated overall portfolio completion: 38%**

---

# Case Studies

## Case 01 — Member Healthcare Service Journey

This case study demonstrates the full member journey from plan purchase to consultation history.

### End-to-End Flow

```text
Buy Plan
→ Complete Payment
→ Create Member Account
→ Member Login
→ Display Clinic Registration QR Code
→ Clinic Scans QR Code
→ Select Insurer
→ Select Service Type
→ Select Doctor
→ Select Benefit
→ Submit Eligibility Request (API 1)
→ Doctor Consultation
→ Submit Consultation Result (API 2)
→ Update Usage Record
→ View History
```

Failure path:

```text
Eligibility Failed
→ Support Verification
→ Correct Data or Configuration
→ Retry Eligibility Request
```

### Customer Journey

![Case 01 Customer Journey](diagrams/case01_customer_journey_clean.png)

[Open SVG version](diagrams/case01_customer_journey_clean.svg)

### Swimlane Diagram

![Case 01 Swimlane](diagrams/case01_member_service_swimlane_clean.png)

[Open SVG version](diagrams/case01_member_service_swimlane_clean.svg)

### Case 01 Deliverables

- [Case overview](case_studies/case_01_member_health_service/overview.md)
- [Business requirements](case_studies/case_01_member_health_service/business_requirements.md)
- [User stories](case_studies/case_01_member_health_service/user_stories.md)
- [Acceptance criteria](case_studies/case_01_member_health_service/acceptance_criteria.md)
- [Test scenarios](case_studies/case_01_member_health_service/test_scenarios.md)
- [API validation checklist](case_studies/case_01_member_health_service/api_validation.md)
- [Regression summary](case_studies/case_01_member_health_service/regression_summary.md)
- [UAT workbook](reports/case01_uat_workbook.xlsx)

### Synthetic UAT Result Summary

| Metric | Result |
|---|---:|
| Total test cases | 18 |
| Passed | 15 |
| Failed | 2 |
| Blocked | 1 |
| Pass rate | 83.3% |
| Open high/critical defects | 2 |

The synthetic UAT conclusion does not recommend release until:

1. The incompatible-benefit dependency defect is resolved and retested.
2. API 2 duplicate-record protection is implemented and retested.
3. The blocked end-to-end traceability check can be completed.

### Skills Demonstrated

- Business requirement analysis
- Customer journey mapping
- Swimlane process design
- User story writing
- Given / When / Then acceptance criteria
- UAT test-case design
- Requirement Traceability Matrix
- API request and response validation
- Defect and regression tracking
- UAT release recommendation

---

## Case 02 — Order Management Regression Testing

A fictional operations portal manages active orders, pending-payment orders, historical orders and previous-year records.

Planned topics:

- Auto-hide logic for previous-year unpaid orders
- Active, pending-payment and history views
- Button and checkout validation
- Order-detail and export validation
- Requirement traceability
- Defect retesting and regression summary

[Open Case 02 overview](case_studies/case_02_order_management/overview.md)

---

## Case 03 — Operations Data Validation

Synthetic operational records will be validated for:

- Missing and duplicate records
- Account and registration outcomes
- Clinic, doctor and insurer reference matching
- Agreed-fee mismatches
- Payment-to-clinic mismatches
- GM and non-GM business rules
- Voucher and record-reference consistency
- Master-field and source-field comparison

Planned outputs:

- Synthetic input datasets
- Python validation scripts
- Multi-sheet Excel reports
- Validation summary dashboard

[Open Case 03 overview](case_studies/case_03_operations_validation/overview.md)

---

## Repository Structure

```text
healthcare-insurance-ba-uat-portfolio/
├── README.md
├── requirements.txt
├── case_studies/
│   ├── case_01_member_health_service/
│   ├── case_02_order_management/
│   └── case_03_operations_validation/
├── data/
│   ├── synthetic/
│   └── reference/
├── diagrams/
├── docs/
├── reports/
├── scripts/
├── src/
├── dashboard/
└── tests/
```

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

## Reproduce Case 01 Diagrams

Create a virtual environment:

```powershell
python -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Generate the diagrams:

```powershell
.\.venv\Scripts\python.exe -m scripts.generate_case01_diagrams_clean
```

## Privacy and Anonymisation

This portfolio preserves only generic business logic, documentation methods and technical approaches.

It does not contain:

- Real patient or customer information
- Real insurer, clinic or doctor data
- Real production screenshots
- Real API endpoints, tokens or credentials
- Real payment or claim records
- Confidential business documents

See the full [privacy statement](docs/privacy_statement.md).

## Role and Contributions

This portfolio demonstrates the ability to:

- Translate ambiguous business requests into structured requirements
- Model user and system interactions
- Design traceable UAT coverage
- Validate UI, API and data behaviour
- Record expected and actual results
- Manage defects, clarifications and regression testing
- Build reproducible reporting workflows

See [role and contributions](docs/role_and_contributions.md).

## Roadmap

### Phase 1 — Foundation
- [x] Repository structure
- [x] Scope and privacy statement
- [x] Role and contribution statement

### Phase 2 — Case 01
- [x] Business requirements
- [x] Customer journey
- [x] Swimlane diagram
- [x] User stories
- [x] Acceptance criteria
- [x] Test scenarios
- [x] UAT workbook
- [x] API checklist
- [x] Defect log
- [x] Regression summary
- [ ] Final evidence screenshots and presentation polish

### Phase 3 — Case 02
- [ ] User story and acceptance criteria
- [ ] Test cases
- [ ] Requirement Traceability Matrix
- [ ] Defect and regression summary

### Phase 4 — Case 03
- [ ] Synthetic data generation
- [ ] Validation rules
- [ ] Python automation
- [ ] Excel output report
- [ ] Dashboard

### Phase 5 — Final Portfolio Release
- [ ] Final QA
- [ ] GitHub repository publishing
- [ ] Screenshots
- [ ] Release notes
