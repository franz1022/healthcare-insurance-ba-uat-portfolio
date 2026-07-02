from __future__ import annotations

from pathlib import Path
import py_compile
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "README.md",
    "docs/project_progress.md",
    "docs/privacy_statement.md",
    "case_studies/case_01_member_health_service/overview.md",
    "case_studies/case_02_order_management/overview.md",
    "case_studies/case_03_operations_validation/overview.md",
    "dashboard/app.py",
    "dashboard/data_loader.py",
    "dashboard/README.md",
    "dashboard/requirements.txt",
    "reports/case01_uat_workbook.xlsx",
    "reports/case02_order_management_uat.xlsx",
    "reports/case03_validation_report.xlsx",
    "reports/case03_validation_report_generated.xlsx",
    "diagrams/case01_customer_journey_clean.png",
    "diagrams/case01_member_service_swimlane_clean.png",
    "diagrams/case02_order_status_workflow.png",
    "diagrams/case03_operations_validation_workflow.png",
    "scripts/validate_case03_operations.py",
    "scripts/check_case03_dashboard.py",
    "tests/test_case03_validation.py",
    "tests/test_case03_dashboard.py",
]

PYTHON_FILES = [
    "dashboard/app.py",
    "dashboard/data_loader.py",
    "scripts/generate_case03_synthetic_data.py",
    "scripts/validate_case03_operations.py",
    "scripts/check_case03_dashboard.py",
    "tests/test_case03_validation.py",
    "tests/test_case03_dashboard.py",
]

FORBIDDEN_PATTERNS = ["~$*.xlsx", "*.tmp", "*.bak", "__pycache__"]


def main() -> None:
    failures, warnings = [], []
    print("Healthcare Insurance BA/UAT Portfolio Release Check")
    print("=" * 55)
    print("\n[1] Required files")
    for relative_path in REQUIRED_PATHS:
        path = PROJECT_ROOT / relative_path
        if path.exists():
            print(f"PASS  {relative_path}")
        else:
            print(f"FAIL  {relative_path}")
            failures.append(f"Missing required file: {relative_path}")
    print("\n[2] Python syntax")
    for relative_path in PYTHON_FILES:
        path = PROJECT_ROOT / relative_path
        if not path.exists():
            continue
        try:
            py_compile.compile(str(path), doraise=True)
            print(f"PASS  {relative_path}")
        except py_compile.PyCompileError as error:
            print(f"FAIL  {relative_path}: {error.msg}")
            failures.append(f"Python syntax error: {relative_path}")
    print("\n[3] Temporary and accidental files")
    for pattern in FORBIDDEN_PATTERNS:
        matches = [p for p in PROJECT_ROOT.rglob(pattern) if ".git" not in p.parts and ".venv" not in p.parts]
        if matches:
            for path in matches:
                relative = path.relative_to(PROJECT_ROOT)
                print(f"WARN  {relative}")
                warnings.append(f"Temporary file: {relative}")
        else:
            print(f"PASS  No matches for {pattern}")
    accidental_dash_m = PROJECT_ROOT / "-m"
    if accidental_dash_m.exists():
        print("FAIL  Accidental root file: -m")
        failures.append("Accidental root file exists: -m")
    else:
        print("PASS  No accidental '-m' file")
    screenshot = PROJECT_ROOT / "docs" / "images" / "case03_dashboard_overview.png"
    if screenshot.exists():
        print("PASS  Dashboard screenshot is present")
    else:
        print("WARN  Dashboard screenshot not added yet: docs/images/case03_dashboard_overview.png")
        warnings.append("Dashboard screenshot is not present")
    print("\n[4] Result")
    print(f"Failures: {len(failures)}")
    print(f"Warnings: {len(warnings)}")
    if failures:
        print("\nRelease check failed:")
        for item in failures:
            print(f"- {item}")
        sys.exit(1)
    print("\nRelease check passed.")
    if warnings:
        print("Warnings should be reviewed before public publishing.")


if __name__ == "__main__":
    main()
