from __future__ import annotations

from io import BytesIO
from pathlib import Path
from typing import BinaryIO, Mapping

import pandas as pd


REQUIRED_COLUMNS: dict[str, set[str]] = {
    "Payment_Validation": {
        "Record_ID",
        "Insurer_Code",
        "Validation_Status",
        "Exception_Count",
        "Payment_to_Clinic",
        "Expected_Agreed_Fee",
        "Fee_Difference",
    },
    "Exception_Detail": {
        "Exception_ID",
        "Record_ID",
        "Rule_ID",
        "Exception_Type",
        "Severity",
    },
    "Payment_Summary": {
        "Insurer_Code",
        "Total_Records",
        "OK_Records",
        "Need_Check_Records",
        "Exception_Items",
        "Reported_Payment",
        "Expected_Payment",
        "Difference",
    },
    "Account_Result": {
        "Account_ID",
        "Expected_Outcome",
        "Derived_Outcome",
        "Validation_Status",
    },
    "Master_Field_Result": {
        "Document_ID",
        "Source_Field",
        "Comparison_Result",
    },
}


def clean_column_name(value: object) -> str:
    """Return a trimmed string for workbook column names."""
    if value is None or pd.isna(value):
        return ""
    return str(value).strip()


def _excel_source(source: str | Path | bytes | bytearray | BinaryIO) -> object:
    if isinstance(source, (bytes, bytearray)):
        return BytesIO(source)
    return source


def detect_header_row(
    source: str | Path | bytes | bytearray | BinaryIO,
    sheet_name: str,
    required_columns: set[str],
    max_rows: int = 12,
) -> int:
    """
    Detect the real header row.

    The generated validation report uses:
    row 1 = title
    row 2 = blank
    row 3 = field headers

    This function also supports a workbook whose headers begin on row 1.
    """
    excel_source = _excel_source(source)
    preview = pd.read_excel(
        excel_source,
        sheet_name=sheet_name,
        header=None,
        nrows=max_rows,
        dtype=object,
    )

    for row_index, row in preview.iterrows():
        values = {
            clean_column_name(value)
            for value in row.tolist()
            if clean_column_name(value)
        }
        if required_columns.issubset(values):
            return int(row_index)

    raise ValueError(
        f"Unable to detect the header row in sheet '{sheet_name}'. "
        f"Required columns: {sorted(required_columns)}"
    )


def read_result_sheet(
    source: str | Path | bytes | bytearray | BinaryIO,
    sheet_name: str,
    required_columns: set[str],
) -> pd.DataFrame:
    """Read one dashboard sheet and validate its structure."""
    header_row = detect_header_row(source, sheet_name, required_columns)

    dataframe = pd.read_excel(
        _excel_source(source),
        sheet_name=sheet_name,
        header=header_row,
    )
    dataframe.columns = [
        clean_column_name(column)
        for column in dataframe.columns
    ]
    dataframe = dataframe.dropna(how="all").reset_index(drop=True)

    missing_columns = required_columns.difference(dataframe.columns)
    if missing_columns:
        raise ValueError(
            f"Sheet '{sheet_name}' is missing columns: "
            f"{sorted(missing_columns)}"
        )

    return dataframe


def load_dashboard_data(
    source: str | Path | bytes | bytearray | BinaryIO,
) -> dict[str, pd.DataFrame]:
    """Load and validate all sheets required by the Streamlit dashboard."""
    return {
        sheet_name: read_result_sheet(
            source,
            sheet_name,
            required_columns,
        )
        for sheet_name, required_columns in REQUIRED_COLUMNS.items()
    }


def calculate_kpis(
    data: Mapping[str, pd.DataFrame],
) -> dict[str, float | int]:
    """Calculate the main portfolio metrics displayed on the dashboard."""
    payments = data["Payment_Validation"]
    exceptions = data["Exception_Detail"]
    accounts = data["Account_Result"]
    fields = data["Master_Field_Result"]

    total_records = int(len(payments))
    ok_records = int(
        payments["Validation_Status"]
        .astype(str)
        .eq("OK")
        .sum()
    )
    need_check_records = int(
        payments["Validation_Status"]
        .astype(str)
        .eq("Need Check")
        .sum()
    )
    pass_rate = (
        ok_records / total_records
        if total_records
        else 0.0
    )

    account_mismatches = int(
        accounts["Validation_Status"]
        .astype(str)
        .eq("Mismatch")
        .sum()
    )

    master_field_issues = int(
        fields["Comparison_Result"]
        .astype(str)
        .isin(["Mismatch", "Missing"])
        .sum()
    )

    high_critical = int(
        exceptions["Severity"]
        .astype(str)
        .isin(["High", "Critical"])
        .sum()
    )

    fee_difference = pd.to_numeric(
        payments["Fee_Difference"],
        errors="coerce",
    ).fillna(0).sum()

    return {
        "total_records": total_records,
        "ok_records": ok_records,
        "need_check_records": need_check_records,
        "pass_rate": float(pass_rate),
        "exception_items": int(len(exceptions)),
        "high_critical": high_critical,
        "fee_difference": float(fee_difference),
        "account_mismatches": account_mismatches,
        "master_field_issues": master_field_issues,
    }


def filter_payment_records(
    dataframe: pd.DataFrame,
    insurers: list[str] | None = None,
    statuses: list[str] | None = None,
) -> pd.DataFrame:
    """Filter payment records without modifying the original dataframe."""
    filtered = dataframe.copy()

    if insurers:
        filtered = filtered[
            filtered["Insurer_Code"].astype(str).isin(insurers)
        ]

    if statuses:
        filtered = filtered[
            filtered["Validation_Status"].astype(str).isin(statuses)
        ]

    return filtered.reset_index(drop=True)


def filter_exceptions(
    dataframe: pd.DataFrame,
    severities: list[str] | None = None,
    exception_types: list[str] | None = None,
) -> pd.DataFrame:
    """Filter exception rows by severity and exception type."""
    filtered = dataframe.copy()

    if severities:
        filtered = filtered[
            filtered["Severity"].astype(str).isin(severities)
        ]

    if exception_types:
        filtered = filtered[
            filtered["Exception_Type"].astype(str).isin(exception_types)
        ]

    return filtered.reset_index(drop=True)


def dataframe_to_csv(dataframe: pd.DataFrame) -> bytes:
    """Return a UTF-8 BOM CSV suitable for Excel download."""
    return dataframe.to_csv(index=False).encode("utf-8-sig")
