from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


OUTPUT_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "synthetic"
    / "case03_operations_input_generated.xlsx"
)


def build_synthetic_data() -> dict[str, pd.DataFrame]:
    clinics = pd.DataFrame(
        [
            ["CLINIC-001", "Harbour Health Centre", "Central", "Active"],
            ["CLINIC-002", "Evergreen Medical Clinic", "Kowloon", "Active"],
            ["CLINIC-003", "Sunrise Integrated Clinic", "New Territories", "Active"],
            ["CLINIC-004", "Legacy Clinic", "Central", "Inactive"],
        ],
        columns=["Clinic_ID", "Clinic_Name", "Region", "Status"],
    )

    doctors = pd.DataFrame(
        [
            ["DOC-001", "Dr Alpha", "CLINIC-001", "GP", "Active"],
            ["DOC-002", "Dr Beta", "CLINIC-001", "SP", "Active"],
            ["DOC-003", "Dr Gamma", "CLINIC-002", "GP", "Active"],
            ["DOC-004", "Dr Delta", "CLINIC-002", "TMC", "Active"],
            ["DOC-005", "Dr Epsilon", "CLINIC-003", "SP", "Active"],
            ["DOC-006", "Dr Zeta", "CLINIC-003", "GP", "Active"],
            ["DOC-007", "Dr Legacy", "CLINIC-004", "GP", "Inactive"],
        ],
        columns=["Doctor_ID", "Doctor_Name", "Clinic_ID", "Service_Type", "Status"],
    )

    doctor_lookup = doctors.set_index("Doctor_ID").to_dict("index")
    fee_rows: list[list[object]] = []
    fee_id = 1

    for insurer in ["INS-A", "INS-B", "INS-C"]:
        for plan_type in ["GM", "Non-GM"]:
            for doctor_id in [f"DOC-{i:03d}" for i in range(1, 7)]:
                doctor = doctor_lookup[doctor_id]
                service_type = doctor["Service_Type"]
                benefit_code = f"BEN-{service_type}-01"
                base_fee = {"GP": 350.0, "SP": 620.0, "TMC": 420.0}[service_type]
                insurer_adjustment = {"INS-A": 0.0, "INS-B": 30.0, "INS-C": -20.0}[insurer]
                plan_adjustment = 50.0 if plan_type == "Non-GM" else 0.0
                fee_rows.append(
                    [
                        f"FEE-{fee_id:03d}",
                        insurer,
                        plan_type,
                        doctor["Clinic_ID"],
                        doctor_id,
                        service_type,
                        benefit_code,
                        base_fee + insurer_adjustment + plan_adjustment,
                        "Active",
                    ]
                )
                fee_id += 1

    fee_master = pd.DataFrame(
        fee_rows,
        columns=[
            "Fee_ID", "Insurer_Code", "Plan_Type", "Clinic_ID", "Doctor_ID",
            "Service_Type", "Benefit_Code", "Agreed_Fee", "Status",
        ],
    )

    fee_lookup = fee_master.set_index(
        ["Insurer_Code", "Plan_Type", "Clinic_ID", "Doctor_ID", "Service_Type", "Benefit_Code"]
    )["Agreed_Fee"].to_dict()

    payment_rows: list[list[object]] = []
    start_date = datetime(2026, 5, 1)

    for i in range(1, 61):
        doctor_id = f"DOC-{((i - 1) % 6) + 1:03d}"
        doctor = doctor_lookup[doctor_id]
        insurer = ["INS-A", "INS-B", "INS-C"][(i - 1) % 3]
        plan_type = "Non-GM" if i % 4 in (0, 1) else "GM"
        service_type = doctor["Service_Type"]
        benefit_code = f"BEN-{service_type}-01"
        service_date = start_date + timedelta(days=i)
        transaction_date = service_date + timedelta(days=i % 3)
        fee_key = (
            insurer, plan_type, doctor["Clinic_ID"], doctor_id,
            service_type, benefit_code,
        )
        payment_rows.append(
            [
                f"REC-2026-{i:04d}",
                f"MEM-{1000+i:05d}",
                insurer,
                plan_type,
                doctor["Clinic_ID"],
                doctor_id,
                service_type,
                benefit_code,
                service_date,
                transaction_date,
                f"VCH-2026-{i:04d}",
                fee_lookup[fee_key],
                True if plan_type == "Non-GM" else None,
                f"member{i:04d}@example.test",
                ["Active", "Active", "Pending"][i % 3],
            ]
        )

    payment_rows[7][0] = payment_rows[6][0]
    payment_rows[11][4] = "CLINIC-999"
    payment_rows[17][5] = ""
    payment_rows[22][11] = float(payment_rows[22][11]) + 150.0
    payment_rows[27][12] = None
    payment_rows[30][10] = payment_rows[29][10]
    payment_rows[35][13] = ""
    payment_rows[41][4] = "CLINIC-001"
    payment_rows[48][8] = payment_rows[48][9] + timedelta(days=3)
    payment_rows[54][7] = "BEN-X-99"
    payment_rows[57][14] = "Unknown"
    payment_rows[59][6] = "TMC"

    payments = pd.DataFrame(
        payment_rows,
        columns=[
            "Record_ID", "Member_ID", "Insurer_Code", "Plan_Type", "Clinic_ID",
            "Doctor_ID", "Service_Type", "Benefit_Code", "Service_Date",
            "Transaction_Date", "Voucher", "Payment_to_Clinic",
            "Non_GM_Crosscheck", "Email", "Account_Status",
        ],
    )

    accounts = pd.DataFrame(
        [
            ["ACC-001", "case01@example.test", "Female", "Failed", "Registered", "Yes", "Unable to log in"],
            ["ACC-002", "case02@example.test", "Female", "Not Attempted", "Not Registered", "No", "Email not registered"],
            ["ACC-003", "case03@example.test", "Male", "Success", "Registered", "Yes", "Male account"],
            ["ACC-004", "case04@example.test", "Female", "Success", "Registered", "Yes", "Successful"],
            ["ACC-005", "case05@example.test", "Female", "Not Attempted", "Unknown", "No", "No information"],
            ["ACC-006", "case06@example.test", "Female", "Success", "Registered", "Yes", "Successful"],
            ["ACC-007", "", "Female", "Failed", "Not Registered", "No", "Email not registered"],
            ["ACC-008", "case08@example.test", "Male", "Failed", "Registered", "Yes", "Unable to log in"],
            ["ACC-009", "case09@example.test", "Female", "Success", "Registered", "No", "No information"],
            ["ACC-010", "case10@example.test", "Female", "Success", "Registered", "Yes", "Successful"],
        ],
        columns=[
            "Account_ID", "Email", "Gender", "Login_Status",
            "Registration_Status", "Record_Found", "Expected_Outcome",
        ],
    )

    fields = pd.DataFrame(
        [
            ["DOCSET-001", "Member Name", "Alice Chan", "Alice Chan", "Text"],
            ["DOCSET-002", "Member Name", "  BOB LEE ", "Bob Lee", "Text"],
            ["DOCSET-003", "Date of Birth", "1990/05/20", "1990-05-20", "Date"],
            ["DOCSET-004", "Agreed Fee", "350", "350.00", "Numeric"],
            ["DOCSET-005", "Clinic Name", "Evergreen Clinic", "Evergreen Medical Clinic", "Text"],
            ["DOCSET-006", "Policy Number", "", "POL-0006", "Text"],
            ["DOCSET-007", "Service Date", "30-06-2026", "2026-06-30", "Date"],
            ["DOCSET-008", "Payment Amount", "620.0", "620.00", "Numeric"],
            ["DOCSET-009", "Doctor Name", "Dr. Gamma", "Dr Gamma", "Text"],
            ["DOCSET-010", "Benefit Code", "BEN-GP-01", "BEN-GP-01", "Text"],
            ["DOCSET-011", "Member ID", "MEM-10011", "", "Text"],
            ["DOCSET-012", "Insurer Code", "ins-a", "INS-A", "Text"],
        ],
        columns=["Document_ID", "Source_Field", "OCR_Output", "Master_Field_Value", "Data_Type"],
    )

    return {
        "Payment_Records": payments,
        "Agreed_Fee_Master": fee_master,
        "Clinic_Master": clinics,
        "Doctor_Master": doctors,
        "Account_Verification": accounts,
        "Master_Field_Source": fields,
    }


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    sheets = build_synthetic_data()

    with pd.ExcelWriter(OUTPUT_PATH, engine="openpyxl") as writer:
        for sheet_name, dataframe in sheets.items():
            dataframe.to_excel(writer, sheet_name=sheet_name, index=False)

    print(f"Created: {OUTPUT_PATH}")
    for name, dataframe in sheets.items():
        print(f"{name}: {len(dataframe)} rows")


if __name__ == "__main__":
    main()
