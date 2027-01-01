"""Compare the result tables with the numbers written in the texts.

reference/manuscript_values.csv  first manuscript draft (24 December 2026), RQ1 to RQ5
reference/text_values.csv        numbers added later to the README and the manuscript

Both files were typed by hand from the texts. They must never be regenerated from the
result tables, or the comparison would be circular. A value passes if the result rounds
to the printed number.
"""
import csv
import sys
from decimal import Decimal

import pandas as pd

from common import ROOT, TABLES


def look_up(table, where, column):
    rows = table
    for condition in filter(None, where.split("; ")):
        name, value = condition.split("=", 1)
        rows = rows[rows[name] == value]
    if len(rows) != 1:
        raise SystemExit(f"{where}: expected one row, found {len(rows)}")
    return float(rows[column].iloc[0])


def half_unit(printed):
    """Half a unit in the last printed digit, e.g. 0.005 for -11.58."""
    return float(Decimal(5).scaleb(Decimal(printed).as_tuple().exponent - 1))


def check(filename, label):
    with open(ROOT / "reference" / filename, newline="", encoding="utf-8") as f:
        expected = list(csv.DictReader(f))

    tables, failures = {}, 0
    for row in expected:
        name = row["table"]
        if name not in tables:
            tables[name] = pd.read_csv(TABLES / f"{name}.csv")
        value = look_up(tables[name], row["where"], row["column"])
        printed = row["printed"]
        if abs(value - float(printed)) > half_unit(printed) * 1.0001:
            failures += 1
            print(f"DIFFERS  {name} | {row['where']} | {row['column']}: "
                  f"text {printed}, result {value:.6g}")
    print(f"{len(expected) - failures} of {len(expected)} {label} reproduced")
    return failures


def main():
    failures = check("manuscript_values.csv", "manuscript values")
    failures += check("text_values.csv", "values added later")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
