"""Clean a CSV file: trim whitespace, drop empty/duplicate rows.

Usage:
    python csv_cleaner.py input.csv output.csv [--keep-duplicates]
"""
import argparse
import csv
import sys


def clean_row(row):
    return { (k.strip() if k else k): (v.strip() if isinstance(v, str) else v) for k, v in row.items() if k }


def main():
    parser = argparse.ArgumentParser(description='Clean a CSV file')
    parser.add_argument('input', help='Input CSV path')
    parser.add_argument('output', help='Output CSV path')
    parser.add_argument('--keep-duplicates', action='store_true', help='Keep duplicate rows')
    args = parser.parse_args()

    with open(args.input, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit('Input CSV has no header row')
        fields = [h.strip() for h in reader.fieldnames if h and h.strip()]
        rows, seen = [], set()
        for raw in reader:
            row = clean_row(raw)
            if not any(row.values()):
                continue
            key = tuple(row.get(f, '') for f in fields)
            if not args.keep_duplicates and key in seen:
                continue
            seen.add(key)
            rows.append(row)

    with open(args.output, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
    print(f'Wrote {len(rows)} rows to {args.output}')


if __name__ == '__main__':
    main()
