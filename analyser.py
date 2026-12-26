"""Pure logic: data in, results out. No printing and no file access."""
import csv
import io
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import NamedTuple

COLUMNS = ("date", "product", "category", "quantity", "price")


class Sale(NamedTuple):
    date: date
    product: str
    category: str
    quantity: int
    price: Decimal

    @property
    def revenue(self):
        return self.quantity * self.price


def parse_row(row):
    """Turn one CSV row (dict) into a Sale, or raise ValueError."""
    if None in row:
        raise ValueError("too many columns")
    values = {name: (row.get(name) or "").strip() for name in COLUMNS}
    missing = [name for name, value in values.items() if not value]
    if missing:
        raise ValueError("missing " + ", ".join(missing))
    try:
        day = date.fromisoformat(values["date"])
    except ValueError:
        raise ValueError("invalid date") from None
    try:
        quantity = int(values["quantity"])
    except ValueError:
        raise ValueError("quantity must be a whole number") from None
    if quantity < 1:
        raise ValueError("quantity must be at least 1")
    try:
        price = Decimal(values["price"])
    except InvalidOperation:
        raise ValueError("price must be a number") from None
    if not price.is_finite() or price < 0:
        raise ValueError("price must be zero or more")
    return Sale(day, values["product"], values["category"], quantity, price)


def parse_sales(text):
    """Return (sales, errors); errors are (line_number, reason) pairs."""
    text = text.lstrip("\ufeff")
    if not text.strip():
        return [], []
    reader = csv.DictReader(io.StringIO(text))
    reader.fieldnames = [h.strip().lower() for h in reader.fieldnames]
    absent = [name for name in COLUMNS if name not in reader.fieldnames]
    if absent:
        raise ValueError("CSV is missing columns: " + ", ".join(absent))
    sales, errors = [], []
    for row in reader:
        try:
            sales.append(parse_row(row))
        except ValueError as error:
            errors.append((reader.line_num, str(error)))
    return sales, errors


def total_revenue(sales):
    total = Decimal("0")
    for sale in sales:
        total = total + sale.revenue
    return total


def _revenue_by(sales, key):
    totals = {}
    for sale in sales:
        name = getattr(sale, key)
        totals[name] = totals.get(name, Decimal("0")) + sale.revenue
    return totals


def revenue_by_category(sales):
    return _revenue_by(sales, "category")


def top_products(sales, n=3):
    """Top n products by revenue, including anything tied with the nth."""
    ranked = sorted(_revenue_by(sales, "product").items(),
                    key=lambda item: (-item[1], item[0]))
    if n <= 0:
        return []
    if len(ranked) <= n:
        return ranked
    cutoff = ranked[n - 1][1]
    return [item for item in ranked if item[1] >= cutoff]


def best_day(sales):
    """(date, revenue) of the best day, earliest wins a tie; None if empty."""
    totals = _revenue_by(sales, "date")
    if not totals:
        return None
    return min(totals.items(), key=lambda item: (-item[1], item[0]))


def average_order_value(sales):
    if not sales:
        return Decimal("0")
    return total_revenue(sales) / len(sales)


def filter_by_category(sales, categories):
    return [sale for sale in sales if sale.category in categories]
