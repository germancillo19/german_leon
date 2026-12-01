#!/usr/bin/env python3
"""
Cable Label Generator: TIA-606-B style labels for hospital networks.

Author: Germán León Galdos
Built while labeling CAT6A cabling for five public hospitals in Ica, Peru.

Label format:
    [SEDE]-[GDS-ID]-[SW##]-[##PS]-[J##]
    e.g. HRI-GDS01-SW02-24PS-J07

Usage:
    python label_generator.py input.csv                # print labels
    python label_generator.py input.csv -o labels.csv  # save labels
    python label_generator.py --check HRI-GDS01-SW02-24PS-J07
"""

import argparse
import csv
import re
import sys
from collections import Counter

LABEL_RE = re.compile(r"^[A-Z]{2,6}-GDS\d{2}-SW\d{2}-\d{2}PS-J\d{2}$")


def build_label(sede: str, gds: int, switch: int, port: int, jack: int) -> str:
    """Build one label from its parts."""
    sede = sede.strip().upper()
    if not re.fullmatch(r"[A-Z]{2,6}", sede):
        raise ValueError(f"Invalid site code: {sede!r} (use 2-6 letters, e.g. HRI)")
    for name, value, top in (("gds", gds, 99), ("switch", switch, 99),
                             ("port", port, 48), ("jack", jack, 99)):
        if not 1 <= value <= top:
            raise ValueError(f"{name}={value} out of range 1-{top}")
    return f"{sede}-GDS{gds:02d}-SW{switch:02d}-{port:02d}PS-J{jack:02d}"


def is_valid(label: str) -> bool:
    """Check that a label follows the standard format."""
    return bool(LABEL_RE.match(label.strip().upper()))


def from_csv(path: str) -> list[dict]:
    """Read rows with columns: sede, gds, switch, port, jack, location (optional)."""
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                label = build_label(row["sede"], int(row["gds"]), int(row["switch"]),
                                    int(row["port"]), int(row["jack"]))
            except (KeyError, ValueError) as e:
                print(f"Line {i}: skipped ({e})", file=sys.stderr)
                continue
            rows.append({"label": label, "location": row.get("location", "").strip()})
    return rows


def main() -> None:
    p = argparse.ArgumentParser(description="TIA-606-B cable label generator")
    p.add_argument("csv", nargs="?", help="input CSV file")
    p.add_argument("-o", "--output", help="output CSV file")
    p.add_argument("--check", help="validate a single label")
    args = p.parse_args()

    if args.check:
        ok = is_valid(args.check)
        print(f"{args.check}: {'VALID' if ok else 'INVALID'}")
        sys.exit(0 if ok else 1)

    if not args.csv:
        p.error("give an input CSV or use --check")

    rows = from_csv(args.csv)

    dupes = [l for l, n in Counter(r["label"] for r in rows).items() if n > 1]
    if dupes:
        print(f"WARNING: duplicate labels found: {', '.join(dupes)}", file=sys.stderr)

    if args.output:
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["label", "location"])
            w.writeheader()
            w.writerows(rows)
        print(f"{len(rows)} labels written to {args.output}")
    else:
        for r in rows:
            print(f"{r['label']:<28} {r['location']}")


if __name__ == "__main__":
    main()
