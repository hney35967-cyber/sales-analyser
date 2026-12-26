"""Command-line entry point. Usage: python main.py [file.csv]"""
import sys
from pathlib import Path

from analyser import parse_sales
from report import build_report

DEFAULT = Path(__file__).parent / "sales.csv"


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    try:
        sales, errors = parse_sales(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        sys.exit(f"Could not analyse {path}: {error}")
    print(build_report(sales, errors))


if __name__ == "__main__":
    main()
