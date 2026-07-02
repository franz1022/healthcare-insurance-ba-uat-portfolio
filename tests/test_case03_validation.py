from __future__ import annotations

import unittest

from scripts.validate_case03_operations import (
    derive_account_outcome,
    normalize_date,
    normalize_numeric,
    normalize_text,
)


class Case03ValidationTests(unittest.TestCase):
    def test_text_normalisation(self) -> None:
        self.assertEqual(normalize_text("  BOB LEE "), "bob lee")
        self.assertEqual(normalize_text("Dr. Gamma"), "dr gamma")

    def test_date_normalisation(self) -> None:
        self.assertEqual(normalize_date("1990/05/20"), "1990-05-20")
        self.assertEqual(normalize_date("30-06-2026"), "2026-06-30")

    def test_numeric_normalisation(self) -> None:
        self.assertEqual(normalize_numeric("350"), "350.00")
        self.assertEqual(normalize_numeric("620.0"), "620.00")

    def test_account_rule_priority(self) -> None:
        row = {
            "Email": "",
            "Gender": "Female",
            "Login_Status": "Failed",
            "Registration_Status": "Not Registered",
            "Record_Found": "No",
        }
        self.assertEqual(derive_account_outcome(row), "Email not registered")

    def test_failed_login_before_gender_rule(self) -> None:
        row = {
            "Email": "case@example.test",
            "Gender": "Male",
            "Login_Status": "Failed",
            "Registration_Status": "Registered",
            "Record_Found": "Yes",
        }
        self.assertEqual(derive_account_outcome(row), "Unable to log in")


if __name__ == "__main__":
    unittest.main()
