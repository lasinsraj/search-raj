#!/usr/bin/env python3
"""Summarise an AI answer log.

  python3 visibility.py log.csv --brand "Acme" [--previous older.csv]

Columns: date,engine,prompt,run,brand_mentioned,site_cited,position,brands_named,sources,sentiment
brand_mentioned and site_cited are yes or no. brands_named and sources are separated by semicolons.
"""
import argparse, csv, sys
from collections import Counter, defaultdict
from math import sqrt

NEED = ["engine", "prompt", "brand_mentioned", "site_cited"]


def yes(v):
    return (v or "").strip().lower() in ("yes", "y", "1", "true")


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("engine") or "").strip()]
    if not rows:
        sys.exit(f"{path} has no rows.")
    miss = [c for c in NEED if c not in rows[0]]
    if miss:
        sys.exit(f"{path} is missing columns: {', '.join(miss)}")
    return rows


def rate(rows, col):
    k, n = sum(yes(r[col]) for r in rows), len(rows)
    p, z = k / n, 1.96
    mid, half = (p + z*z/(2*n)) / (1 + z*z/n), z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
    return k, n, p, max(0, mid - half), min(1, mid + half)


def cell(rows, col):
    k, n, p, lo, hi = rate(rows, col)
    return f"{p:.0%} ({k}/{n}, likely {lo:.0%} to {hi:.0%})"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("log")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--previous")
    a = ap.parse_args()
    rows = load(a.log)
    by = defaultdict(list)
    for r in rows:
        by[r["engine"].strip()].append(r)
    print(f"# AI visibility: {a.brand}\n\n| Engine | Named in answer | Site cited |\n|---|---|---|")
    for e in sorted(by):
        print(f"| {e} | {cell(by[e], 'brand_mentioned')} | {cell(by[e], 'site_cited')} |")
    print(f"| All | {cell(rows, 'brand_mentioned')} | {cell(rows, 'site_cited')} |")
    if len(rows) < 30:
        print("\nFewer than 30 answers were logged, so treat these numbers as a rough guide.")
    for col, head in (("brands_named", "Brands named most"), ("sources", "Sources cited most")):
        c = Counter()
        for r in rows:
            c.update({x.strip().lower(): 1 for x in (r.get(col) or "").split(";") if x.strip()})
        if c:
            print(f"\n## {head}\n")
            for name, k in c.most_common(12):
                print(f"- {name}: {k} of {len(rows)} answers")
    p = defaultdict(list)
    for r in rows:
        p[r["prompt"].strip()].append(r)
    gaps = [q for q, rs in p.items() if not any(yes(r["brand_mentioned"]) for r in rs)]
    print(f"\n## Prompts where {a.brand} never appears ({len(gaps)} of {len(p)})\n")
    print("\n".join(f"- {q}" for q in gaps) or "None.")
    if a.previous:
        old = load(a.previous)
        print("\n## Change since the previous log\n")
        for col, label in (("brand_mentioned", "Named"), ("site_cited", "Cited")):
            x, y = rate(old, col), rate(rows, col)
            sure = y[3] > x[4] or y[4] < x[3]
            print(f"- {label}: {x[2]:.0%} to {y[2]:.0%}. " + ("A real change is likely." if sure else "This could be normal variation."))
        if {r["prompt"].strip() for r in old} != set(p):
            print("- The two logs use different prompts, so the comparison is not like for like.")


if __name__ == "__main__":
    main()
