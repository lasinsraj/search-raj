#!/usr/bin/env python3
"""Turn Search Console performance exports into a work list. Standard library only.

  python3 gsc_report.py export.zip --brand "acme,acme tours"
  python3 gsc_report.py this-month.zip --previous last-month.zip
  python3 gsc_report.py Queries.csv Pages.csv

In Search Console: Performance > Export > Download CSV. An export made with a date comparison also works.
"""
import argparse, csv, io, re, sys, zipfile
from collections import defaultdict
from pathlib import Path
from statistics import median

METRICS = ("clicks", "impressions", "ctr", "position")


def num(v):
    v = (v or "").strip().replace("%", "").replace("\u00a0", "").replace(" ", "")
    if "," in v and "." in v:
        v = v.replace(",", "")
    elif re.fullmatch(r"\d{1,3}(,\d{3})+", v):
        v = v.replace(",", "")
    else:
        v = v.replace(",", ".")
    try:
        return float(v)
    except ValueError:
        return None


def read_table(text):
    """Return (kind, current rows, previous rows or None). A row is name -> metrics."""
    rows = list(csv.reader(io.StringIO(text.lstrip("\ufeff"))))
    if len(rows) < 2:
        return None, {}, None
    head = [h.strip().lower() for h in rows[0]]
    kind = "query" if "quer" in head[0] else "page" if "page" in head[0] else "date" if head[0] == "date" else None
    cols = {m: [i for i, h in enumerate(head) if i and h.endswith(m)] for m in METRICS}
    if kind is None or not cols["clicks"] or not cols["impressions"]:
        return None, {}, None
    paired = all(len(cols[m]) == 2 for m in METRICS)
    out = []
    for side in range(2 if paired else 1):
        d = {}
        for r in rows[1:]:
            if len(r) < len(head):
                continue
            v = {m: num(r[cols[m][side]]) if cols[m] else None for m in METRICS}
            d[r[0].strip()] = {"clicks": v["clicks"] or 0, "impressions": v["impressions"] or 0, "position": v["position"]}
        out.append(d)
    return kind, out[0], out[1] if paired else None


def load(paths):
    cur, prev = {}, {}
    for path in map(Path, paths):
        texts = []
        if path.suffix.lower() == ".zip":
            with zipfile.ZipFile(path) as z:
                for n in z.infolist():
                    if n.filename.lower().endswith(".csv") and n.file_size < 50_000_000:
                        texts.append(z.read(n).decode("utf-8-sig", "replace"))
        else:
            texts.append(path.read_text(encoding="utf-8-sig", errors="replace"))
        for t in texts:
            kind, a, b = read_table(t)
            if kind:
                cur[kind] = a
                if b is not None:
                    prev[kind] = b
    if not cur:
        sys.exit("No query, page or date table found. Export from Search Console with the language set to English.")
    return cur, prev


def total(d):
    return sum(r["clicks"] for r in d.values()), sum(r["impressions"] for r in d.values())


def ctr(r):
    return r["clicks"] / r["impressions"] if r["impressions"] else 0


def table(head, rows):
    print("| " + " | ".join(head) + " |\n|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(str(x).replace("|", "\\|") for x in r) + " |")


def low_ctr(rows, floor):
    """Rows whose CTR is under half the median of this site's rows at a similar position."""
    band = defaultdict(list)
    for r in rows.values():
        if r["position"] and r["position"] <= 10.5 and r["impressions"] >= floor:
            band[min(round(r["position"]), 10)].append(ctr(r))
    out = []
    for name, r in rows.items():
        if not r["position"] or r["position"] > 10.5 or r["impressions"] < floor:
            continue
        p = min(round(r["position"]), 10)
        peers = [c for q in (p - 1, p, p + 1) for c in band.get(q, [])]
        if len(peers) >= 5 and ctr(r) < median(peers) / 2:
            out.append((round((median(peers) - ctr(r)) * r["impressions"]), name, r, median(peers)))
    return sorted(out, key=lambda x: -x[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--previous", nargs="+", default=[])
    ap.add_argument("--brand", default="", help="brand spellings, separated by commas")
    ap.add_argument("--min-impressions", type=int, default=50)
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    cur, prev = load(a.files)
    if a.previous:
        prev = load(a.previous)[0]
    brand = [b.strip().lower() for b in a.brand.split(",") if b.strip()]
    is_brand = lambda q: any(b in q.lower() for b in brand)
    print("# Search Console work list\n")

    src = "date" if "date" in cur else "page" if "page" in cur else "query"
    c, i = total(cur[src])
    print(f"Clicks {c:,.0f}, impressions {i:,.0f} (from the {src} table).", end="")
    if src in prev:
        pc, pi = total(prev[src])
        print(f" Before: clicks {pc:,.0f}, impressions {pi:,.0f}.", end="")
        if src == "date" and len(cur[src]) != len(prev[src]):
            print(f" The periods differ in length ({len(cur[src])} and {len(prev[src])} days), so totals are not comparable.", end="")
    print()
    q = cur.get("query", {})
    if q:
        if brand:
            bc = sum(r["clicks"] for n, r in q.items() if is_brand(n))
            qc = total(q)[0]
            print(f"\nBrand searches: {bc:,.0f} of {qc:,.0f} clicks in the query table.")
        plain = {n: r for n, r in q.items() if not is_brand(n)}
        if not brand:
            print("\nNo brand name was given, so brand searches are mixed in below.")
        print("\n## Seen but not clicked\n\nPosition 10 or better, with less than half the usual click rate of this site's searches at a similar position. An AI answer, map or ads can cause this too, so look at the live results.\n")
        rows = low_ctr(plain, a.min_impressions)[:a.top]
        if rows:
            table(["Search", "Impressions", "Clicks", "Position", "Click rate", "Usual here"],
                  [(n, f"{r['impressions']:,.0f}", f"{r['clicks']:,.0f}", f"{r['position']:.1f}", f"{ctr(r):.1%}", f"{m:.1%}") for _, n, r, m in rows])
        else:
            print("None found, or too little data to compare.")
        print("\n## Close to page one\n\nPosition 8 to 20, most impressions first. Improve the page that already ranks.\n")
        near = sorted(((n, r) for n, r in plain.items() if r["position"] and 8 <= r["position"] <= 20 and r["impressions"] >= a.min_impressions),
                      key=lambda x: -x[1]["impressions"])[:a.top]
        if near:
            table(["Search", "Impressions", "Clicks", "Position"], [(n, f"{r['impressions']:,.0f}", f"{r['clicks']:,.0f}", f"{r['position']:.1f}") for n, r in near])
        else:
            print("None with enough impressions.")
    for kind, label in (("page", "Pages"), ("query", "Searches")):
        if kind not in cur or kind not in prev:
            continue
        diff = []
        for n in set(cur[kind]) | set(prev[kind]):
            x, y = prev[kind].get(n), cur[kind].get(n)
            diff.append(((y or {"clicks": 0})["clicks"] - (x or {"clicks": 0})["clicks"], n, x, y))
        for title, part in (("lost", sorted((d for d in diff if d[0] < 0), key=lambda d: (d[0], d[1]))[:a.top]),
                            ("gained", sorted((d for d in diff if d[0] > 0), key=lambda d: (-d[0], d[1]))[:a.top])):
            print(f"\n## {label} that {title} clicks\n")
            if not part:
                print("None.")
                continue
            show = lambda r, k: "not listed" if r is None else (f"{r[k]:,.0f}" if k != "position" else (f"{r[k]:.1f}" if r[k] else "-"))
            table([label[:-1] if kind == "page" else "Search", "Change", "Clicks before", "Clicks now", "Impressions before", "Impressions now", "Position before", "Position now"],
                  [(n, f"{d:+,.0f}", show(x, "clicks"), show(y, "clicks"), show(x, "impressions"), show(y, "impressions"), show(x, "position"), show(y, "position")) for d, n, x, y in part])
    print("\n## Limits\n\n- Exports hold at most 1,000 rows, and Search Console hides rare searches. \"Not listed\" doesn't mean zero.\n- Average position moves when new searches appear. Judge by clicks and leads.")


if __name__ == "__main__":
    main()
