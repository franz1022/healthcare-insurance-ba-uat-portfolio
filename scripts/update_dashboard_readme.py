from __future__ import annotations

from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[1]
README_PATH = PROJECT_ROOT / "README.md"
PROGRESS_PATH = PROJECT_ROOT / "docs" / "project_progress.md"

DASHBOARD_SECTION = r"""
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

A final GitHub-ready dashboard screenshot will be stored in
`docs/images/case03_dashboard_overview.png`.
""".strip()

DASHBOARD_PROGRESS = r"""
### Streamlit Dashboard

- Interactive KPI overview
- Payment-record filters
- Exception severity and type filters
- Insurer-level reconciliation table
- Account-verification review
- Master-field comparison review
- Filtered CSV downloads
- Compatible report upload
- Dashboard data-source validation
- Four dashboard helper tests
- Nine total Case 03 tests passing
""".strip()


def replace_or_insert_h2(text: str, heading: str, replacement: str, fallback_before_pattern: str) -> str:
    pattern = rf"(?ms)^##\\s+{re.escape(heading)}\\s*$.*?(?=^##\\s+|\\Z)"
    if re.search(pattern, text):
        return re.sub(pattern, replacement + "\n\n", text, count=1)
    fallback = re.search(fallback_before_pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    if fallback:
        return text[:fallback.start()].rstrip() + "\n\n" + replacement + "\n\n" + text[fallback.start():].lstrip()
    return text.rstrip() + "\n\n" + replacement + "\n"


def replace_progress_value(text: str, percentage: int) -> str:
    patterns = [
        r"(?im)(\\*\\*Estimated overall portfolio completion:\\s*)\\d+%",
        r"(?im)(\\*\\*Estimated completion:\\s*)\\d+%",
        r"(?im)(Estimated overall portfolio completion:\\s*)\\d+%",
        r"(?im)(Estimated completion:\\s*)\\d+%",
    ]
    for pattern in patterns:
        if re.search(pattern, text):
            return re.sub(pattern, rf"\\g<1>{percentage}%", text, count=1)
    return text


def update_progress_table(text: str) -> str:
    replacements = {
        "Case 03 — Operations Data Validation": ("Near complete", "85%"),
        "Case 03": ("Core validation and dashboard complete", "85%"),
        "Python validation automation": ("Core engine complete", "90%"),
        "Automation": ("Core engine complete", "90%"),
        "Streamlit dashboard": ("Core dashboard complete", "85%"),
        "Dashboard": ("Core dashboard complete", "85%"),
        "Final GitHub polish and release": ("In progress", "20%"),
        "Final release": ("In progress", "20%"),
    }
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] not in replacements:
            continue
        status, progress = replacements[cells[0]]
        if re.fullmatch(r"\\d+%", cells[1]):
            cells[1], cells[2] = progress, status
        else:
            cells[1], cells[2] = status, progress
        lines[index] = "| " + " | ".join(cells) + " |"
    return "\n".join(lines)


def add_case03_dashboard_links(text: str) -> str:
    anchor = "- [Automated tests](tests/test_case03_validation.py)"
    additions = (
        "- [Streamlit dashboard](dashboard/app.py)\n"
        "- [Dashboard data loader](dashboard/data_loader.py)\n"
        "- [Dashboard guide](dashboard/README.md)\n"
        "- [Dashboard tests](tests/test_case03_dashboard.py)"
    )
    if additions.splitlines()[0] in text:
        return text
    if anchor in text:
        return text.replace(anchor, anchor + "\n" + additions, 1)
    return text


def mark_dashboard_roadmap_complete(text: str) -> str:
    text = re.sub(r"(?im)^- \\[ \\] Interactive Streamlit dashboard\\s*$", "- [x] Interactive Streamlit dashboard", text)
    text = re.sub(r"(?im)^- \\[ \\] Dashboard\\s*$", "- [x] Dashboard", text)
    return text


def update_readme() -> None:
    if not README_PATH.exists():
        raise FileNotFoundError(f"README not found: {README_PATH}")
    text = README_PATH.read_text(encoding="utf-8-sig")
    text = replace_progress_value(text, 82)
    text = update_progress_table(text)
    text = add_case03_dashboard_links(text)
    text = mark_dashboard_roadmap_complete(text)
    text = replace_or_insert_h2(
        text,
        "Interactive Streamlit Dashboard",
        DASHBOARD_SECTION,
        r"^##\\s+(Technology Stack|Repository Structure|Privacy and Anonymisation)\\b.*$",
    )
    README_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")


def update_progress_document() -> None:
    if not PROGRESS_PATH.exists():
        raise FileNotFoundError(f"Progress document not found: {PROGRESS_PATH}")
    text = PROGRESS_PATH.read_text(encoding="utf-8-sig")
    text = replace_progress_value(text, 82)
    text = update_progress_table(text)
    pattern = r"(?ms)^###\\s+Streamlit Dashboard\\s*$.*?(?=^###\\s+|^##\\s+|\\Z)"
    if re.search(pattern, text):
        text = re.sub(pattern, DASHBOARD_PROGRESS + "\n\n", text, count=1)
    else:
        marker = re.search(r"^##\\s+Remaining Work\\b.*$", text, flags=re.IGNORECASE | re.MULTILINE)
        if marker:
            text = text[:marker.start()].rstrip() + "\n\n" + DASHBOARD_PROGRESS + "\n\n" + text[marker.start():].lstrip()
        else:
            text = text.rstrip() + "\n\n" + DASHBOARD_PROGRESS + "\n"
    next_task_pattern = r"(?ms)^##\\s+Next Immediate Task\\s*$.*?(?=^##\\s+|\\Z)"
    next_task = (
        "## Next Immediate Task\n\n"
        "Capture final dashboard and report screenshots, complete the GitHub "
        "release checklist, and prepare the repository for publishing."
    )
    if re.search(next_task_pattern, text):
        text = re.sub(next_task_pattern, next_task + "\n", text, count=1)
    else:
        text = text.rstrip() + "\n\n" + next_task + "\n"
    PROGRESS_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")


def main() -> None:
    update_readme()
    update_progress_document()
    print(f"Updated: {README_PATH}")
    print(f"Updated: {PROGRESS_PATH}")
    print("Dashboard integration completed successfully.")
    print("Overall portfolio progress set to 82%.")
    print("Next task: screenshots and GitHub release preparation.")


if __name__ == "__main__":
    main()
