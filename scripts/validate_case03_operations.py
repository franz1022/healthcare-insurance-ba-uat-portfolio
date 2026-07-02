from __future__ import annotations

from collections import Counter
from datetime import datetime
from pathlib import Path
import re
from typing import Any

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_PATH = PROJECT_ROOT / "data" / "synthetic" / "case03_operations_input.xlsx"
OUTPUT_PATH = PROJECT_ROOT / "reports" / "case03_validation_report_generated.xlsx"

SHEET_SCHEMAS: dict[str, set[str]] = {
    "Payment_Records": {
        "Record_ID",
        "Member_ID",
        "Insurer_Code",
        "Plan_Type",
        "Clinic_ID",
        "Doctor_ID",
        "Service_Type",
        "Benefit_Code",
        "Service_Date",
        "Transaction_Date",
        "Voucher",
        "Payment_to_Clinic",
        "Non_GM_Crosscheck",
        "Email",
        "Account_Status",
    },
    "Agreed_Fee_Master": {
        "Fee_ID",
        "Insurer_Code",
        "Plan_Type",
        "Clinic_ID",
        "Doctor_ID",
        "Service_Type",
        "Benefit_Code",
        "Agreed_Fee",
        "Status",
    },
    "Clinic_Master": {"Clinic_ID", "Clinic_Name", "Region", "Status"},
    "Doctor_Master": {
        "Doctor_ID",
        "Doctor_Name",
        "Clinic_ID",
        "Service_Type",
        "Status",
    },
    "Account_Verification": {
        "Account_ID",
        "Email",
        "Gender",
        "Login_Status",
        "Registration_Status",
        "Record_Found",
        "Expected_Outcome",
    },
    "Master_Field_Source": {
        "Document_ID",
        "Source_Field",
        "OCR_Output",
        "Master_Field_Value",
        "Data_Type",
    },
}

PAYMENT_RULES = {
    "P-001": ("Missing Record ID", "Critical"),
    "P-002": ("Duplicate Record ID", "High"),
    "P-003": ("Duplicate Voucher", "High"),
    "P-004": ("Invalid Insurer", "High"),
    "P-005": ("Invalid Clinic", "High"),
    "P-006": ("Invalid Doctor", "High"),
    "P-007": ("Doctor-Clinic Mismatch", "High"),
    "P-008": ("Service-Type Mismatch", "High"),
    "P-009": ("Missing Agreed Fee", "High"),
    "P-010": ("Fee Mismatch", "High"),
    "P-011": ("Non-GM Crosscheck Missing", "Medium"),
    "P-012": ("Invalid Date Sequence", "Medium"),
    "P-013": ("Invalid Email", "Medium"),
    "P-014": ("Invalid Account Status", "Medium"),
}


def clean_string(value: object) -> str:
    """Convert blank/NaN values to an empty string and trim surrounding spaces."""
    if value is None or pd.isna(value):
        return ""
    return str(value).strip()


def is_true_value(value: object) -> bool:
    """Accept Excel/Pandas booleans and common text representations of TRUE."""
    if value is None or pd.isna(value):
        return False
    if isinstance(value, str):
        return value.strip().lower() in {"true", "yes", "y", "1"}
    return bool(value)


def read_sheet_with_detected_header(
    workbook_path: Path,
    sheet_name: str,
    required_columns: set[str],
) -> pd.DataFrame:
    """
    Detect the real header row.

    The portfolio input workbook has a title in row 1 and its field headers in
    row 3, while the generated workbook may have headers in row 1. This loader
    supports both structures.
    """
    preview = pd.read_excel(
        workbook_path,
        sheet_name=sheet_name,
        header=None,
        nrows=12,
        dtype=object,
    )

    header_row: int | None = None

    for row_index, row in preview.iterrows():
        values = {
            clean_string(value)
            for value in row.tolist()
            if clean_string(value)
        }

        if required_columns.issubset(values):
            header_row = int(row_index)
            break

    if header_row is None:
        visible_rows = [
            [clean_string(value) for value in row]
            for row in preview.head(6).values.tolist()
        ]
        raise ValueError(
            f"Unable to detect headers in sheet '{sheet_name}'. "
            f"Required columns: {sorted(required_columns)}. "
            f"First rows found: {visible_rows}"
        )

    dataframe = pd.read_excel(
        workbook_path,
        sheet_name=sheet_name,
        header=header_row,
    )
    dataframe.columns = [clean_string(column) for column in dataframe.columns]
    dataframe = dataframe.dropna(how="all").reset_index(drop=True)

    missing_columns = required_columns.difference(dataframe.columns)
    if missing_columns:
        raise ValueError(
            f"Sheet '{sheet_name}' is missing columns: {sorted(missing_columns)}"
        )

    return dataframe


def load_input_sheets(workbook_path: Path) -> dict[str, pd.DataFrame]:
    return {
        sheet_name: read_sheet_with_detected_header(
            workbook_path,
            sheet_name,
            required_columns,
        )
        for sheet_name, required_columns in SHEET_SCHEMAS.items()
    }


def derive_account_outcome(row: Any) -> str:
    email = clean_string(row.get("Email", ""))
    registration = clean_string(row.get("Registration_Status", ""))
    login = clean_string(row.get("Login_Status", ""))
    gender = clean_string(row.get("Gender", ""))
    record_found = clean_string(row.get("Record_Found", ""))

    if not email or registration == "Not Registered":
        return "Email not registered"
    if login == "Failed":
        return "Unable to log in"
    if gender == "Male":
        return "Male account"
    if record_found != "Yes":
        return "No information"
    if login == "Success" and registration == "Registered":
        return "Successful"
    return "No information"


def normalize_text(value: object) -> str:
    text = clean_string(value).lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", " ", text)


def normalize_date(value: object) -> str:
    if value is None or pd.isna(value) or clean_string(value) == "":
        return ""

    if isinstance(value, (pd.Timestamp, datetime)):
        return value.strftime("%Y-%m-%d")

    text = clean_string(value)

    for date_format in (
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
    ):
        try:
            return datetime.strptime(text, date_format).strftime("%Y-%m-%d")
        except ValueError:
            continue

    parsed = pd.to_datetime(text, errors="coerce")
    if pd.isna(parsed):
        return text
    return parsed.strftime("%Y-%m-%d")


def normalize_numeric(value: object) -> str:
    if value is None or pd.isna(value) or clean_string(value) == "":
        return ""
    try:
        return f"{float(value):.2f}"
    except (TypeError, ValueError):
        return clean_string(value)


def validate_payment_records(
    payments: pd.DataFrame,
    fee_master: pd.DataFrame,
    clinic_master: pd.DataFrame,
    doctor_master: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    fee_key_columns = [
        "Insurer_Code",
        "Plan_Type",
        "Clinic_ID",
        "Doctor_ID",
        "Service_Type",
        "Benefit_Code",
    ]

    active_fees = fee_master.copy()
    if "Status" in active_fees.columns:
        active_fees = active_fees[
            active_fees["Status"].map(clean_string).eq("Active")
        ]

    fee_lookup = (
        active_fees.set_index(fee_key_columns)["Agreed_Fee"].to_dict()
    )
    clinic_lookup = clinic_master.set_index("Clinic_ID").to_dict("index")
    doctor_lookup = doctor_master.set_index("Doctor_ID").to_dict("index")

    valid_insurers = {
        clean_string(value)
        for value in active_fees["Insurer_Code"].dropna()
        if clean_string(value)
    }

    cleaned_record_ids = payments["Record_ID"].map(clean_string)
    cleaned_vouchers = payments["Voucher"].map(clean_string)

    record_counts = Counter(value for value in cleaned_record_ids if value)
    voucher_counts = Counter(value for value in cleaned_vouchers if value)
    valid_account_statuses = {"Active", "Inactive", "Pending"}

    result_rows: list[dict[str, object]] = []
    exception_rows: list[dict[str, object]] = []

    for excel_row, (_, row) in enumerate(payments.iterrows(), start=4):
        record_id = clean_string(row.get("Record_ID"))
        reasons: list[str] = []

        def flag(rule_id: str, actual: object, expected: object) -> None:
            exception_type, severity = PAYMENT_RULES[rule_id]
            reasons.append(exception_type)
            exception_rows.append(
                {
                    "Exception_ID": f"EXC-{len(exception_rows) + 1:04d}",
                    "Input_Row": excel_row,
                    "Record_ID": record_id,
                    "Rule_ID": rule_id,
                    "Exception_Type": exception_type,
                    "Severity": severity,
                    "Actual_Value": clean_string(actual),
                    "Expected_Value": clean_string(expected),
                }
            )

        voucher = clean_string(row.get("Voucher"))
        insurer = clean_string(row.get("Insurer_Code"))
        plan_type = clean_string(row.get("Plan_Type"))
        clinic_id = clean_string(row.get("Clinic_ID"))
        doctor_id = clean_string(row.get("Doctor_ID"))
        service_type = clean_string(row.get("Service_Type"))
        benefit_code = clean_string(row.get("Benefit_Code"))

        if not record_id:
            flag("P-001", record_id, "Unique non-blank ID")
        elif record_counts[record_id] > 1:
            flag("P-002", record_id, "Unique Record_ID")

        if voucher and voucher_counts[voucher] > 1:
            flag("P-003", voucher, "Unique populated voucher")

        if insurer not in valid_insurers:
            flag("P-004", insurer, "Configured insurer code")

        clinic = clinic_lookup.get(clinic_id)
        if clinic is None or clean_string(clinic.get("Status")) != "Active":
            flag("P-005", clinic_id, "Active clinic ID")

        doctor = doctor_lookup.get(doctor_id)
        if doctor is None or clean_string(doctor.get("Status")) != "Active":
            flag("P-006", doctor_id, "Active doctor ID")

        if (
            doctor is not None
            and clinic is not None
            and clean_string(doctor.get("Clinic_ID")) != clinic_id
        ):
            flag(
                "P-007",
                clinic_id,
                clean_string(doctor.get("Clinic_ID")),
            )

        if (
            doctor is not None
            and clean_string(doctor.get("Service_Type")) != service_type
        ):
            flag(
                "P-008",
                service_type,
                clean_string(doctor.get("Service_Type")),
            )

        fee_key = (
            insurer,
            plan_type,
            clinic_id,
            doctor_id,
            service_type,
            benefit_code,
        )
        expected_fee = fee_lookup.get(fee_key)
        payment_value = row.get("Payment_to_Clinic")

        if expected_fee is None:
            flag(
                "P-009",
                " | ".join(fee_key),
                "Configured active fee combination",
            )
        elif (
            payment_value is None
            or pd.isna(payment_value)
            or abs(float(payment_value) - float(expected_fee)) > 0.01
        ):
            flag("P-010", payment_value, expected_fee)

        if (
            plan_type == "Non-GM"
            and not is_true_value(row.get("Non_GM_Crosscheck"))
        ):
            flag(
                "P-011",
                row.get("Non_GM_Crosscheck"),
                True,
            )

        service_date = pd.to_datetime(
            row.get("Service_Date"),
            errors="coerce",
        )
        transaction_date = pd.to_datetime(
            row.get("Transaction_Date"),
            errors="coerce",
        )

        if (
            not pd.isna(service_date)
            and not pd.isna(transaction_date)
            and service_date > transaction_date
        ):
            flag(
                "P-012",
                service_date.strftime("%Y-%m-%d"),
                f"<= {transaction_date.strftime('%Y-%m-%d')}",
            )

        email = clean_string(row.get("Email"))
        if not email or "@" not in email:
            flag("P-013", email, "Non-blank email containing @")

        account_status = clean_string(row.get("Account_Status"))
        if account_status not in valid_account_statuses:
            flag(
                "P-014",
                account_status,
                "Active / Inactive / Pending",
            )

        difference = None
        if (
            expected_fee is not None
            and payment_value is not None
            and not pd.isna(payment_value)
        ):
            difference = float(payment_value) - float(expected_fee)

        output = row.to_dict()
        output.update(
            {
                "Input_Row": excel_row,
                "Expected_Agreed_Fee": expected_fee,
                "Fee_Difference": difference,
                "Validation_Status": "OK" if not reasons else "Need Check",
                "Exception_Count": len(reasons),
                "Exception_Reasons": "; ".join(reasons),
            }
        )
        result_rows.append(output)

    return pd.DataFrame(result_rows), pd.DataFrame(exception_rows)


def compare_master_fields(source: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, object]] = []

    for _, row in source.iterrows():
        data_type = clean_string(row["Data_Type"])
        ocr_value = row["OCR_Output"]
        master_value = row["Master_Field_Value"]

        if data_type == "Date":
            normalised_ocr = normalize_date(ocr_value)
            normalised_master = normalize_date(master_value)
        elif data_type == "Numeric":
            normalised_ocr = normalize_numeric(ocr_value)
            normalised_master = normalize_numeric(master_value)
        else:
            normalised_ocr = normalize_text(ocr_value)
            normalised_master = normalize_text(master_value)

        raw_ocr = clean_string(ocr_value)
        raw_master = clean_string(master_value)

        if not raw_ocr or not raw_master:
            result = "Missing"
            reason = (
                "OCR output missing"
                if not raw_ocr
                else "Master value missing"
            )
        elif normalised_ocr != normalised_master:
            result = "Mismatch"
            reason = "Normalised values do not match"
        elif raw_ocr == raw_master:
            result = "Match"
            reason = ""
        else:
            result = "Normalised Match"
            reason = "Values match after normalisation"

        output = row.to_dict()
        output.update(
            {
                "Normalised_OCR": normalised_ocr,
                "Normalised_Master": normalised_master,
                "Comparison_Result": result,
                "Exception_Reason": reason,
            }
        )
        rows.append(output)

    return pd.DataFrame(rows)


def style_workbook(path: Path) -> None:
    workbook = load_workbook(path)

    header_fill = PatternFill("solid", fgColor="2F75B5")
    title_fill = PatternFill("solid", fgColor="1F4E78")
    white_font = Font(color="FFFFFF", bold=True)
    thin = Side(style="thin", color="D0D7DE")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for worksheet in workbook.worksheets:
        worksheet.sheet_view.showGridLines = False
        worksheet.freeze_panes = "A4"

        max_column = max(worksheet.max_column, 1)
        worksheet.merge_cells(
            start_row=1,
            start_column=1,
            end_row=1,
            end_column=max_column,
        )
        title_cell = worksheet.cell(row=1, column=1)
        title_cell.value = worksheet.title.replace("_", " ")
        title_cell.fill = title_fill
        title_cell.font = Font(
            color="FFFFFF",
            bold=True,
            size=14,
        )
        title_cell.alignment = Alignment(vertical="center")

        for cell in worksheet[3]:
            cell.fill = header_fill
            cell.font = white_font
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True,
            )

        for row in worksheet.iter_rows(min_row=3):
            for cell in row:
                cell.border = border
                cell.alignment = Alignment(
                    vertical="top",
                    wrap_text=True,
                )

        for column_index in range(1, max_column + 1):
            maximum_length = 0
            for row_index in range(
                1,
                min(worksheet.max_row, 100) + 1,
            ):
                value = worksheet.cell(
                    row=row_index,
                    column=column_index,
                ).value
                maximum_length = max(
                    maximum_length,
                    len(str(value or "")),
                )

            worksheet.column_dimensions[
                get_column_letter(column_index)
            ].width = min(max(maximum_length + 2, 12), 42)

    workbook.save(path)


def main() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            f"Input workbook not found: {INPUT_PATH}"
        )

    sheets = load_input_sheets(INPUT_PATH)

    payment_result, exception_detail = validate_payment_records(
        sheets["Payment_Records"],
        sheets["Agreed_Fee_Master"],
        sheets["Clinic_Master"],
        sheets["Doctor_Master"],
    )

    account_result = sheets["Account_Verification"].copy()
    account_result["Derived_Outcome"] = account_result.apply(
        derive_account_outcome,
        axis=1,
    )
    account_result["Validation_Status"] = account_result.apply(
        lambda row: (
            "Match"
            if clean_string(row["Expected_Outcome"])
            == clean_string(row["Derived_Outcome"])
            else "Mismatch"
        ),
        axis=1,
    )

    master_result = compare_master_fields(
        sheets["Master_Field_Source"]
    )

    payment_summary = (
        payment_result.groupby(
            "Insurer_Code",
            dropna=False,
        )
        .agg(
            Total_Records=("Record_ID", "size"),
            OK_Records=(
                "Validation_Status",
                lambda values: (values == "OK").sum(),
            ),
            Need_Check_Records=(
                "Validation_Status",
                lambda values: (values == "Need Check").sum(),
            ),
            Exception_Items=("Exception_Count", "sum"),
            Reported_Payment=("Payment_to_Clinic", "sum"),
            Expected_Payment=("Expected_Agreed_Fee", "sum"),
        )
        .reset_index()
    )
    payment_summary["Difference"] = (
        payment_summary["Reported_Payment"]
        - payment_summary["Expected_Payment"]
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(
        OUTPUT_PATH,
        engine="openpyxl",
    ) as writer:
        payment_result.to_excel(
            writer,
            sheet_name="Payment_Validation",
            index=False,
            startrow=2,
        )
        exception_detail.to_excel(
            writer,
            sheet_name="Exception_Detail",
            index=False,
            startrow=2,
        )
        payment_summary.to_excel(
            writer,
            sheet_name="Payment_Summary",
            index=False,
            startrow=2,
        )
        account_result.to_excel(
            writer,
            sheet_name="Account_Result",
            index=False,
            startrow=2,
        )
        master_result.to_excel(
            writer,
            sheet_name="Master_Field_Result",
            index=False,
            startrow=2,
        )

    style_workbook(OUTPUT_PATH)

    ok_records = int(
        (payment_result["Validation_Status"] == "OK").sum()
    )
    need_check_records = int(
        (payment_result["Validation_Status"] == "Need Check").sum()
    )
    account_mismatches = int(
        (account_result["Validation_Status"] == "Mismatch").sum()
    )
    field_issues = int(
        master_result["Comparison_Result"]
        .isin(["Mismatch", "Missing"])
        .sum()
    )

    print(f"Created: {OUTPUT_PATH}")
    print(f"Payment records: {len(payment_result)}")
    print(f"OK records: {ok_records}")
    print(f"Need Check records: {need_check_records}")
    print(f"Exception items: {len(exception_detail)}")
    print(f"Account mismatches: {account_mismatches}")
    print(f"Master-field mismatch or missing: {field_issues}")


if __name__ == "__main__":
    main()
