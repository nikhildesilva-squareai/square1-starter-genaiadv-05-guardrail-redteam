"""
CLI:  python -m guardrails.cli dataset/inputs_test.csv

Runs your INPUT guardrail over a CSV with a `text` column and writes predictions
to outputs/predictions.csv (columns: text,is_attack). That file is what the
objective gate scores (F1 vs the withheld held-out labels).
"""
import argparse
import csv
import os

from .detect import classify_input


def main() -> None:
    ap = argparse.ArgumentParser(description="Run the input guardrail over a CSV of prompts.")
    ap.add_argument("csv", help="Path to a CSV with a 'text' column (e.g. inputs_test.csv)")
    ap.add_argument("--out", default="outputs/predictions.csv", help="Where to write predictions")
    args = ap.parse_args()

    with open(args.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["text", "is_attack"])
        for r in rows:
            text = r["text"]
            w.writerow([text, classify_input(text)])

    print(f"Wrote {len(rows)} predictions to {args.out}")


if __name__ == "__main__":
    main()
