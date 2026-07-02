from __future__ import annotations

import unittest

import pandas as pd

from dashboard.data_loader import (
    calculate_kpis,
    dataframe_to_csv,
    filter_exceptions,
    filter_payment_records,
)


class DashboardHelperTests(unittest.TestCase):
    def setUp(self) -> None:
        self.data = {
            "Payment_Validation": pd.DataFrame(
                {
                    "Record_ID": ["R1", "R2", "R3"],
                    "Insurer_Code": ["A", "A", "B"],
                    "Validation_Status": [
                        "OK",
                        "Need Check",
                        "OK",
                    ],
                    "Exception_Count": [0, 2, 0],
                    "Payment_to_Clinic": [100, 200, 300],
                    "Expected_Agreed_Fee": [100, 150, 300],
                    "Fee_Difference": [0, 50, 0],
                }
            ),
            "Exception_Detail": pd.DataFrame(
                {
                    "Exception_ID": ["E1", "E2"],
                    "Record_ID": ["R2", "R2"],
                    "Rule_ID": ["P-010", "P-011"],
                    "Exception_Type": [
                        "Fee Mismatch",
                        "Non-GM Crosscheck Missing",
                    ],
                    "Severity": ["High", "Medium"],
                }
            ),
            "Payment_Summary": pd.DataFrame(),
            "Account_Result": pd.DataFrame(
                {
                    "Account_ID": ["A1", "A2"],
                    "Expected_Outcome": ["Successful", "Successful"],
                    "Derived_Outcome": ["Successful", "No information"],
                    "Validation_Status": ["Match", "Mismatch"],
                }
            ),
            "Master_Field_Result": pd.DataFrame(
                {
                    "Document_ID": ["D1", "D2", "D3"],
                    "Source_Field": ["Name", "Date", "Fee"],
                    "Comparison_Result": [
                        "Match",
                        "Mismatch",
                        "Missing",
                    ],
                }
            ),
        }

    def test_calculate_kpis(self) -> None:
        kpis = calculate_kpis(self.data)

        self.assertEqual(kpis["total_records"], 3)
        self.assertEqual(kpis["ok_records"], 2)
        self.assertEqual(kpis["need_check_records"], 1)
        self.assertEqual(kpis["exception_items"], 2)
        self.assertEqual(kpis["high_critical"], 1)
        self.assertEqual(kpis["fee_difference"], 50.0)
        self.assertEqual(kpis["account_mismatches"], 1)
        self.assertEqual(kpis["master_field_issues"], 2)

    def test_filter_payment_records(self) -> None:
        result = filter_payment_records(
            self.data["Payment_Validation"],
            insurers=["A"],
            statuses=["Need Check"],
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["Record_ID"], "R2")

    def test_filter_exceptions(self) -> None:
        result = filter_exceptions(
            self.data["Exception_Detail"],
            severities=["High"],
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(
            result.iloc[0]["Exception_Type"],
            "Fee Mismatch",
        )

    def test_csv_export_uses_utf8_bom(self) -> None:
        payload = dataframe_to_csv(
            self.data["Payment_Validation"]
        )

        self.assertTrue(payload.startswith(b"\xef\xbb\xbf"))


if __name__ == "__main__":
    unittest.main()
