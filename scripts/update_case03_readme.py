from __future__ import annotations

from pathlib import Path
import re


PROJECT_ROOT = Path(__file__).resolve().parents[1]
README_PATH = PROJECT_ROOT / "README.md"
PROGRESS_PATH = PROJECT_ROOT / "docs" / "project_progress.md"


CASE03_SECTION = r"""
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

### Case 03 Deliverables

- [Case overview](case_studies/case_03_operations_validation/overview.md)
- [Synthetic data model](case_studies/case_03_operations_validation/data_model.md)
- [Validation rule catalogue](case_studies/case_03_operations_validation/validation_rules.md)
- [Validation engine documentation](case_studies/case_03_operations_validation/validation_engine.md)
- [Synthetic formatted input workbook](data/synthetic/case03_operations_input.xlsx)
- [Python-generated input workbook](data/synthetic/case03_operations_input_generated.xlsx)
- [Formatted validation report](reports/case03_validation_report.xlsx)
- [Python-generated validation report](reports/case03_validation_report_generated.xlsx)
- [Synthetic data generator](scripts/generate_case03_synthetic_data.py)
- [Validation engine](scripts/validate_case03_operations.py)
- [Workflow-diagram generator](scripts/generate_case03_validation_workflow.py)
- [Automated tests](tests/test_case03_validation.py)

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
""".strip()


CASE03_ROADMAP = r"""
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
""".strip()


def replace_section(
    text: str,
    heading_pattern: str,
    replacement: str,
    fallback_before: str | None = None,
) -> str:
    """
    Replace a Markdown H2/H3 section through the next heading at the same level.
    If no matching section exists, insert it before a known later heading.
    """
    match = re.search(heading_pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    if match:
        heading_line = match.group(0)
        level = len(heading_line) - len(heading_line.lstrip("#"))
        next_heading = rf"(?=^{'#' * level}\s+|\Z)"
        end_match = re.search(
            next_heading,
            text[match.end():],
            flags=re.MULTILINE,
        )
        end = match.end() + (end_match.start() if end_match else len(text))
        return text[:match.start()] + replacement + "\n\n" + text[end:].lstrip("\n")

    if fallback_before:
        fallback_match = re.search(
            fallback_before,
            text,
            flags=re.IGNORECASE | re.MULTILINE,
        )
        if fallback_match:
            return (
                text[:fallback_match.start()].rstrip()
                + "\n\n"
                + replacement
                + "\n\n"
                + text[fallback_match.start():].lstrip()
            )

    return text.rstrip() + "\n\n" + replacement + "\n"


def replace_progress_value(text: str, percentage: int) -> str:
    patterns = [
        r"(?im)(\*\*Estimated overall portfolio completion:\s*)\d+%",
        r"(?im)(\*\*Estimated completion:\s*)\d+%",
        r"(?im)(Estimated overall portfolio completion:\s*)\d+%",
        r"(?im)(Estimated completion:\s*)\d+%",
    ]

    for pattern in patterns:
        if re.search(pattern, text):
            return re.sub(pattern, rf"\g<1>{percentage}%", text, count=1)

    marker = "## Current Project Progress"
    if marker in text:
        insertion = f"\n\n**Estimated overall portfolio completion: {percentage}%**"
        return text.replace(marker, marker + insertion, 1)

    return text


def update_progress_table(text: str) -> str:
    replacements = {
        "Project foundation and privacy controls": ("Complete", "100%"),
        "Foundation": ("Complete", "100%"),
        "Case 01 — Member Healthcare Service Journey": ("Near complete", "90%"),
        "Case 01": ("Core BA and UAT deliverables complete", "90%"),
        "Case 02 — Order Management Regression Testing": ("Near complete", "90%"),
        "Case 02": ("Core regression deliverables complete", "90%"),
        "Case 03 — Operations Data Validation": ("Core validation complete", "80%"),
        "Case 03": ("Core validation workflow complete", "80%"),
        "Python validation automation": ("Core engine complete", "85%"),
        "Automation": ("Core engine complete", "85%"),
        "Streamlit dashboard": ("Planned next", "30%"),
        "Dashboard": ("Planned next", "30%"),
        "Final GitHub polish and release": ("Early stage", "10%"),
        "Final release": ("Early stage", "10%"),
    }

    lines = text.splitlines()

    for index, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue

        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue

        label = cells[0]
        if label not in replacements:
            continue

        status, progress = replacements[label]

        # Root README table uses Workstream | Status | Progress.
        # project_progress.md uses Phase | Progress | Current State.
        if cells[1].endswith("%") or re.fullmatch(r"\d+%", cells[1]):
            cells[1] = progress
            cells[2] = status
        else:
            cells[1] = status
            cells[2] = progress

        lines[index] = "| " + " | ".join(cells) + " |"

    return "\n".join(lines)


def update_readme() -> None:
    if not README_PATH.exists():
        raise FileNotFoundError(f"README not found: {README_PATH}")

    text = README_PATH.read_text(encoding="utf-8-sig")

    text = replace_progress_value(text, 72)
    text = update_progress_table(text)

    text = replace_section(
        text,
        r"^##\s+Case\s*03\b.*$",
        CASE03_SECTION,
        fallback_before=r"^##\s+(Technology Stack|Repository Structure|Privacy)\b.*$",
    )

    text = replace_section(
        text,
        r"^###\s+(?:Phase\s*4\s+—\s+)?Case\s*03\b.*$",
        CASE03_ROADMAP,
        fallback_before=r"^###\s+(?:Phase\s*5\b.*|Final Release\b.*)$",
    )

    README_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")


def update_progress_document() -> None:
    if not PROGRESS_PATH.exists():
        raise FileNotFoundError(f"Progress document not found: {PROGRESS_PATH}")

    text = PROGRESS_PATH.read_text(encoding="utf-8-sig")

    text = replace_progress_value(text, 72)
    text = update_progress_table(text)

    completed_case03 = r"""
### Case 03

- Synthetic data model and data dictionary
- Formatted and Python-generated input workbooks
- Payment and master-data validation rules
- Account-verification business rules
- OCR and master-field comparison
- Python validation engine
- 60 payment-record results
- 18 exception-detail items
- Insurer-level payment summary
- Formatted Excel dashboard
- Reproducible workflow diagram
- Five passing unit tests
""".strip()

    # Replace an existing Case 03 completed block when present.
    text = replace_section(
        text,
        r"^###\s+Case\s*03\b.*$",
        completed_case03,
        fallback_before=r"^##\s+(?:Remaining Work|Next Immediate Task|Next Steps)\b.*$",
    )

    next_task_patterns = [
        r"(?s)^##\s+Next Immediate Task\s*\n.*?(?=^##\s+|\Z)",
        r"(?s)^##\s+Next Steps\s*\n.*?(?=^##\s+|\Z)",
    ]
    next_task = (
        "## Next Immediate Task\n\n"
        "Build the Streamlit dashboard for Case 03 and connect it to the "
        "Python-generated validation report."
    )

    replaced = False
    for pattern in next_task_patterns:
        if re.search(pattern, text, flags=re.MULTILINE):
            text = re.sub(
                pattern,
                next_task + "\n",
                text,
                count=1,
                flags=re.MULTILINE,
            )
            replaced = True
            break

    if not replaced:
        text = text.rstrip() + "\n\n" + next_task + "\n"

    PROGRESS_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")


def main() -> None:
    update_readme()
    update_progress_document()

    print(f"Updated: {README_PATH}")
    print(f"Updated: {PROGRESS_PATH}")
    print("Case 03 README integration completed successfully.")
    print("Overall portfolio progress set to 72%.")
    print("Next task: build the Streamlit dashboard.")


if __name__ == "__main__":
    main()
