import unittest

from report import build_report, money


class ReportTests(unittest.TestCase):
    def test_money_uses_thousands_separator_and_two_decimals(self):
        self.assertEqual(money(1234.5), "1,234.50")

    def test_report_says_when_there_are_no_valid_sales(self):
        text = build_report([], [(2, "invalid date")])
        self.assertIn("No valid sales to analyse.", text)
        self.assertIn("line 2: invalid date", text)
