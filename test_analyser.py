import unittest
from datetime import date
from decimal import Decimal

import analyser

HEADER = "date,product,category,quantity,price\n"


def sales_from(rows):
    return analyser.parse_sales(HEADER + rows)[0]


class AnalyserTests(unittest.TestCase):
    def setUp(self):
        self.sales = sales_from("2026-01-05,Pen,Stationery,10,2.50\n"
                                "2026-01-05,Mug,Kitchen,2,8.00\n"
                                "2026-01-06,Pen,Stationery,2,2.50\n")

    def test_total_revenue_sums_quantity_times_price(self):
        self.assertEqual(analyser.total_revenue(self.sales), Decimal("46.00"))

    def test_revenue_by_category_adds_rows_in_same_category(self):
        self.assertEqual(analyser.revenue_by_category(self.sales),
                         {"Stationery": Decimal("30"), "Kitchen": Decimal("16")})

    def test_empty_dataset_returns_zero_revenue(self):
        sales, errors = analyser.parse_sales("")
        self.assertEqual((sales, errors), ([], []))
        self.assertEqual(analyser.total_revenue(sales), Decimal("0"))
        self.assertEqual(analyser.top_products(sales), [])
        self.assertIsNone(analyser.best_day(sales))
        self.assertEqual(analyser.average_order_value(sales), Decimal("0"))

    def test_only_bad_rows_are_all_rejected_with_reasons(self):
        sales, errors = analyser.parse_sales(
            HEADER + "bad,Pen,Stationery,1,2\n"
            "2026-01-05,Pen,Stationery,x,2\n"
            "2026-01-05,Pen,Stationery,1,-2\n"
            "2026-01-05,,Stationery,1,2\n")
        self.assertEqual(sales, [])
        self.assertEqual(errors, [(2, "invalid date"),
                                  (3, "quantity must be a whole number"),
                                  (4, "price must be zero or more"),
                                  (5, "missing product")])

    def test_top_three_includes_products_tied_for_third(self):
        sales = sales_from("".join(
            f"2026-01-05,{name},X,1,{price}\n" for name, price in
            [("E", 10), ("D", 20), ("A", 50), ("C", 20), ("B", 30)]))
        self.assertEqual(analyser.top_products(sales),
                         [("A", 50), ("B", 30), ("C", 20), ("D", 20)])

    def test_quantity_of_zero_is_rejected(self):
        sales, errors = analyser.parse_sales(HEADER + "2026-01-05,Pen,S,0,5\n")
        self.assertEqual(sales, [])
        self.assertEqual(errors, [(2, "quantity must be at least 1")])

    def test_quantity_of_one_is_accepted(self):
        sales = sales_from("2026-01-05,Pen,S,1,5\n")
        self.assertEqual(analyser.total_revenue(sales), Decimal("5"))

    def test_best_day_is_day_with_highest_revenue(self):
        self.assertEqual(analyser.best_day(self.sales),
                         (date(2026, 1, 5), Decimal("41")))

    def test_category_filter_keeps_only_chosen_category(self):
        chosen = analyser.filter_by_category(self.sales, ["Kitchen"])
        self.assertEqual([sale.product for sale in chosen], ["Mug"])

    def test_missing_column_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "price"):
            analyser.parse_sales("date,product,category,quantity\n")
