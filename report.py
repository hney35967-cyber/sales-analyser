"""Formatting only: takes results, returns strings."""
import analyser


def money(amount):
    return f"{amount:,.2f}"


def build_report(sales, errors):
    lines = ["SALES REPORT", "============",
             f"Valid rows: {len(sales)}    Rejected rows: {len(errors)}"]
    if not sales:
        lines.append("No valid sales to analyse.")
    else:
        day, day_total = analyser.best_day(sales)
        lines += [
            f"Total revenue: {money(analyser.total_revenue(sales))}",
            f"Average order: {money(analyser.average_order_value(sales))}",
            f"Best day: {day.isoformat()} ({money(day_total)})",
            "", "Top 3 products (ties included):",
        ]
        lines += [f"  {name}: {money(value)}"
                  for name, value in analyser.top_products(sales)]
        lines += ["", "Revenue by category:"]
        lines += [f"  {name}: {money(value)}" for name, value
                  in sorted(analyser.revenue_by_category(sales).items())]
    if errors:
        lines += ["", "Rejected rows:"]
        lines += [f"  line {number}: {reason}" for number, reason in errors]
    return "\n".join(lines)
