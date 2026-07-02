from __future__ import annotations

from pathlib import Path

from dashboard.data_loader import (
    calculate_kpis,
    load_dashboard_data,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = (
    PROJECT_ROOT
    / "reports"
    / "case03_validation_report_generated.xlsx"
)


def main() -> None:
    if not REPORT_PATH.exists():
        raise FileNotFoundError(
            f"Dashboard source report not found: {REPORT_PATH}"
        )

    data = load_dashboard_data(REPORT_PATH)
    kpis = calculate_kpis(data)

    print(f"Validated dashboard source: {REPORT_PATH}")
    print(f"Sheets loaded: {', '.join(data.keys())}")
    print(f"Payment records: {kpis['total_records']}")
    print(f"OK records: {kpis['ok_records']}")
    print(f"Need Check records: {kpis['need_check_records']}")
    print(f"Pass rate: {kpis['pass_rate']:.1%}")
    print(f"Exception items: {kpis['exception_items']}")
    print(f"High / Critical: {kpis['high_critical']}")
    print(f"Net fee difference: {kpis['fee_difference']:.2f}")
    print(f"Account mismatches: {kpis['account_mismatches']}")
    print(f"Master-field issues: {kpis['master_field_issues']}")

    expected = {
        "total_records": 60,
        "ok_records": 46,
        "need_check_records": 14,
        "exception_items": 18,
        "account_mismatches": 0,
        "master_field_issues": 3,
    }

    mismatches = {
        key: (kpis[key], value)
        for key, value in expected.items()
        if kpis[key] != value
    }

    if mismatches:
        raise AssertionError(
            f"Unexpected dashboard metrics: {mismatches}"
        )

    print("Dashboard data check passed.")


if __name__ == "__main__":
    main()
