"""Report tasks that need a named owner before a community handoff."""

import argparse
import csv
import sys
from pathlib import Path


def check(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, strict=True)
        fields = rows.fieldnames or []
        if not {"task_id", "task", "owner"}.issubset(fields) or len(set(fields)) != len(fields):
            raise ValueError("expected unique headers including task_id, task, owner")

        missing = []
        for number, row in enumerate(rows, start=1):
            if None in row or None in row.values() or not row["task_id"].strip():
                raise ValueError(f"check column count and task_id in record {number}")
            if not row["owner"].strip():
                missing.append((row["task_id"].strip(), row["task"].strip()))

    for task_id, title in missing:
        print(f"{task_id} | {title}")
    print(f"Missing owners: {len(missing)}")
    return int(bool(missing))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        sys.exit(check(args.csv_file))
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.error(str(error))
