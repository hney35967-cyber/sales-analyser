# Sales analyser

Reads a sales CSV and reports total revenue, average order value, best day,
top 3 products (ties included), revenue by category and rejected rows.
It has a command-line version and a Streamlit web app with CSV upload,
category filter, chart and report download.

## Structure

```
sales-analyser/
├── analyser.py        # pure logic: parsing and calculations
├── report.py          # formatting, returns strings
├── main.py            # command-line entry point
├── app.py             # Streamlit entry point
├── test_analyser.py   # logic tests
├── test_report.py     # formatting tests
├── sales.csv          # sample data (includes 2 bad rows)
├── requirements.txt
└── README.md
```

## Run the app

Needs Python 3.9+.

```
python main.py                  # sample data, standard library only
python main.py path/to/file.csv
pip install -r requirements.txt
streamlit run app.py            # web app
```

## Run the tests

Tests use `unittest` (standard library only, nothing to install):

```
python -m unittest -v
```

`requirements.txt` is needed only for the Streamlit app.

## Rules

Quantity must be a whole number of at least 1. Price must be 0 or more.

## Deploy on Streamlit Community Cloud

Push to a public GitHub repository, sign in at share.streamlit.io, create an
app, choose the repository and branch, set the main file to `app.py`, deploy.

## Test results

```
test_best_day_is_day_with_highest_revenue (test_analyser.AnalyserTests.test_best_day_is_day_with_highest_revenue) ... ok
test_category_filter_keeps_only_chosen_category (test_analyser.AnalyserTests.test_category_filter_keeps_only_chosen_category) ... ok
test_empty_dataset_returns_zero_revenue (test_analyser.AnalyserTests.test_empty_dataset_returns_zero_revenue) ... ok
test_missing_column_raises_value_error (test_analyser.AnalyserTests.test_missing_column_raises_value_error) ... ok
test_only_bad_rows_are_all_rejected_with_reasons (test_analyser.AnalyserTests.test_only_bad_rows_are_all_rejected_with_reasons) ... ok
test_quantity_of_one_is_accepted (test_analyser.AnalyserTests.test_quantity_of_one_is_accepted) ... ok
test_quantity_of_zero_is_rejected (test_analyser.AnalyserTests.test_quantity_of_zero_is_rejected) ... ok
test_revenue_by_category_adds_rows_in_same_category (test_analyser.AnalyserTests.test_revenue_by_category_adds_rows_in_same_category) ... ok
test_top_three_includes_products_tied_for_third (test_analyser.AnalyserTests.test_top_three_includes_products_tied_for_third) ... ok
test_total_revenue_sums_quantity_times_price (test_analyser.AnalyserTests.test_total_revenue_sums_quantity_times_price) ... ok
test_money_uses_thousands_separator_and_two_decimals (test_report.ReportTests.test_money_uses_thousands_separator_and_two_decimals) ... ok
test_report_says_when_there_are_no_valid_sales (test_report.ReportTests.test_report_says_when_there_are_no_valid_sales) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.001s

OK
```

## Break-it experiment

In `total_revenue` I changed `total + sale.revenue` to `total - sale.revenue`:

```
.....F...F..
======================================================================
FAIL: test_quantity_of_one_is_accepted (test_analyser.AnalyserTests.test_quantity_of_one_is_accepted)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/sales-analyser/test_analyser.py", line 61, in test_quantity_of_one_is_accepted
    self.assertEqual(analyser.total_revenue(sales), Decimal("5"))
AssertionError: Decimal('-5') != Decimal('5')

======================================================================
FAIL: test_total_revenue_sums_quantity_times_price (test_analyser.AnalyserTests.test_total_revenue_sums_quantity_times_price)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/sales-analyser/test_analyser.py", line 21, in test_total_revenue_sums_quantity_times_price
    self.assertEqual(analyser.total_revenue(self.sales), Decimal("46.00"))
AssertionError: Decimal('-46.00') != Decimal('46.00')

----------------------------------------------------------------------
Ran 12 tests in 0.001s

FAILED (failures=2)
```

After restoring `+`:

```
............
----------------------------------------------------------------------
Ran 12 tests in 0.001s

OK
```
