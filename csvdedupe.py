#!/usr/bin/env python3
"""csvdedupe: remove duplicate rows from a CSV file.

By default two rows are duplicates when every cell matches (after trimming
spaces). Use --key to compare only some columns; the first row with each key
is kept and later ones are dropped.

Usage:
  csvdedupe input.csv > output.csv
  csvdedupe input.csv --key email -o output.csv
"""
import argparse
import csv
import sys

__version__ = "0.1.0"


def resolve_keys(header, keys):
    """Turn --key values (column names or 1-based numbers) into column indexes."""
    if not keys:
        return None  # compare the whole row
    indexes = []
    for key in keys:
        if key in header:
            indexes.append(header.index(key))
        elif key.isdigit() and 1 <= int(key) <= len(header):
            indexes.append(int(key) - 1)
        else:
            raise ValueError(f"no such column: {key!r}")
    return indexes


def dedupe(rows, keys=None):
    """Return (kept_rows, removed_count). First row is the header and is always kept."""
    if not rows:
        return [], 0
    header, body = rows[0], rows[1:]
    indexes = resolve_keys(header, keys)
    seen = set()
    kept = [header]
    removed = 0
    for row in body:
        cells = [c.strip() for c in row]
        if indexes is None:
            key = tuple(cells)
        else:
            key = tuple(cells[i] if i < len(cells) else "" for i in indexes)
        if key in seen:
            removed += 1
            continue
        seen.add(key)
        kept.append(row)
    return kept, removed


def cli(argv=None):
    parser = argparse.ArgumentParser(description="Remove duplicate rows from a CSV file.")
    parser.add_argument("input", help="CSV file to read")
    parser.add_argument("-k", "--key", action="append", default=[],
                        help="column to compare (name or 1-based number); repeat for several")
    parser.add_argument("-o", "--output", help="write here instead of stdout")
    parser.add_argument("--version", action="version", version=f"csvdedupe {__version__}")
    args = parser.parse_args(argv)

    with open(args.input, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    try:
        kept, removed = dedupe(rows, args.key)
    except ValueError as e:
        print(f"csvdedupe: {e}", file=sys.stderr)
        return 2

    out = open(args.output, "w", newline="", encoding="utf-8") if args.output else sys.stdout
    try:
        csv.writer(out).writerows(kept)
    finally:
        if args.output:
            out.close()
    print(f"csvdedupe: removed {removed} duplicate row(s), kept {len(kept) - 1}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(cli())
