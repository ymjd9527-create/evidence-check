"""Compare manually scored QA observations with a fictional or real test plan."""
import argparse
import csv
import json
import sys
from pathlib import Path

FIELDS = ("answer", "citations", "queue")

def load(path):
    with Path(path).open(encoding="utf-8") as stream:
        return json.load(stream)

def index(rows, label):
    if not isinstance(rows, list):
        raise ValueError(f"{label}: expected a JSON array")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"].strip():
            raise ValueError(f"{label}: each row needs a non-empty string id")
        key = row["id"]
        if key in result:
            raise ValueError(f"{label}: duplicate id {key!r}")
        result[key] = row
    return result

def value(field, v):
    if field == "answer" and v in ("supported", "abstained", "incorrect"):
        return v
    if field == "citations" and isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v):
        return set(v)
    if field == "queue" and type(v) is int and v >= 0:
        return v
    raise ValueError(f"invalid {field}: {v!r}")

def assess(plan, observations):
    expected = index(plan, "plan")
    actual = index(observations, "observations")
    if not expected:
        raise ValueError("plan is empty")
    if actual.keys() - expected.keys():
        raise ValueError("unknown observation ids: " + ", ".join(sorted(actual.keys() - expected.keys())))
    results = []
    for key, case in expected.items():
        row = {"id": key}
        for field in FIELDS:
            want = value(field, case.get(field))
            found = actual.get(key, {}).get(field)
            row[field] = "not_run" if found is None else ("pass" if value(field, found) == want else "fail")
        results.append(row)
    return results

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan")
    parser.add_argument("observations")
    args = parser.parse_args(argv)
    try:
        results = assess(load(args.plan), load(args.observations))
    except (OSError, ValueError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2
    writer = csv.DictWriter(sys.stdout, fieldnames=("id", *FIELDS), lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
    return int(any(row[key] != "pass" for row in results for key in FIELDS))

if __name__ == "__main__":
    raise SystemExit(main())
