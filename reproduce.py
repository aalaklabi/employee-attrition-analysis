"""Reproduce the descriptive IBM fictional HR case study from the upstream CSV."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

SNAPSHOT = "a5c31e38bd7fafc9bc333884eb181b06b41b8e5e488e8f7ccb27199fb3be7659"


def tenure_band(years):
    if years < 2:
        return "0–1"
    if years < 5:
        return "2–4"
    if years < 10:
        return "5–9"
    return "10+"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    if sha256(args.input.read_bytes()).hexdigest() != SNAPSHOT:
        raise SystemExit("Use the IBM dataset revision described in README.")
    scopes = defaultdict(Counter)
    seen = set()
    with args.input.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            employee = row["EmployeeNumber"]
            if not employee or employee in seen:
                raise ValueError("Missing or duplicate employee ID")
            seen.add(employee)
            if any(row[field] not in ("Yes", "No") for field in ("Attrition", "OverTime")):
                raise ValueError("Unrecognized binary category")
            outcome = dict(employees=1, exits=row["Attrition"] == "Yes",
                           satisfaction_sum=int(row["JobSatisfaction"]))
            scopes[("overall", "all")].update(outcome)
            scopes[("department", row["Department"])].update(outcome)
            scopes[("overtime", row["OverTime"])].update(outcome)
            scopes[("tenure", tenure_band(int(row["YearsAtCompany"])))].update(outcome)
    if (len(seen), scopes["overall", "all"]["exits"]) != (1470, 237):
        raise SystemExit("Dataset reconciliation failed")
    print(json.dumps([
        dict(scope=scope, group=group, **counts,
             attrition_pct=round(100 * counts["exits"] / counts["employees"], 2))
        for (scope, group), counts in sorted(scopes.items())
    ], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
