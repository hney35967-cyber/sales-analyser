"""Streamlit entry point. Usage: streamlit run app.py"""
from pathlib import Path

import streamlit as st

import analyser
from report import build_report, money

st.set_page_config(page_title="Sales analyser", layout="wide")
st.title("Sales analyser")

upload = st.file_uploader(
    "Upload a CSV with columns: " + ", ".join(analyser.COLUMNS), type="csv")
try:
    if upload:
        text = upload.getvalue().decode("utf-8-sig")
    else:
        st.caption("Showing sample data until you upload a file.")
        sample = Path(__file__).parent / "sales.csv"
        text = sample.read_text(encoding="utf-8")
    sales, errors = analyser.parse_sales(text)
except ValueError as error:
    st.error(f"Could not read this file: {error}")
    st.stop()

categories = sorted({sale.category for sale in sales})
chosen = st.multiselect("Categories", categories, default=categories)
sales = analyser.filter_by_category(sales, chosen)

if sales:
    day, day_total = analyser.best_day(sales)
    a, b, c = st.columns(3)
    a.metric("Total revenue", money(analyser.total_revenue(sales)))
    b.metric("Average order", money(analyser.average_order_value(sales)))
    c.metric(f"Best day: {day.isoformat()}", money(day_total))

    left, right = st.columns(2)
    left.subheader("Top 3 products")
    left.table([{"Product": name, "Revenue": money(value)}
                for name, value in analyser.top_products(sales)])
    totals = analyser.revenue_by_category(sales)
    right.subheader("Revenue by category")
    right.bar_chart({"Category": list(totals),
                     "Revenue": [float(v) for v in totals.values()]},
                    x="Category", y="Revenue")
else:
    st.info("No valid sales to show. Check the file or select a category.")

if errors:
    with st.expander(f"Rejected rows ({len(errors)})"):
        st.table([{"Line": n, "Reason": r} for n, r in errors])

st.download_button("Download report", build_report(sales, errors),
                   file_name="sales_report.txt")
