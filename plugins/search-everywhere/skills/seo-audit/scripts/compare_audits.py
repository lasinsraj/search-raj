#!/usr/bin/env python3
"""Compare two JSON files from site_audit.py: what was fixed, what is new, what remains.

  python3 compare_audits.py november.json december.json
"""
import json, sys


def load(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    probs = {}
    for i in d["issues"]:
        for w in i["where"]:
            probs[(i["code"], w["url"])] = (i["severity"], i["message"])
    return d, probs


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    (old, a), (new, b) = load(sys.argv[1]), load(sys.argv[2])
    if old["site"].replace("www.", "") != new["site"].replace("www.", ""):
        sys.exit(f"Different sites: {old['site']} and {new['site']}")
    seen_old = {p["url"] for p in old["pages"]} | {u for _, u in a} | {old["site"]}
    seen_new = {p["url"] for p in new["pages"]} | {u for _, u in b} | {new["site"]}
    fixed = [k for k in a if k not in b and k[1] in seen_new]
    unknown = [k for k in a if k not in b and k[1] not in seen_new]
    added = [k for k in b if k not in a and k[1] in seen_old]
    first = [k for k in b if k not in a and k[1] not in seen_old]
    same = [k for k in b if k in a]
    order = {"high": 0, "medium": 1, "low": 2}
    print(f"# Before and after: {new['site']}\n\n{old['date']} ({old['pages_checked']} pages) to {new['date']} ({new['pages_checked']} pages)\n")
    print("| Result | Count |\n|---|---|")
    for name, ks in (("Fixed", fixed), ("New problem on a page checked before", added), ("Still there", same),
                     ("On a page checked for the first time", first), ("Page not checked this time, so unknown", unknown)):
        print(f"| {name} | {len(ks)} |")
    for name, ks, src in (("Fixed", fixed, a), ("New problems", added, b), ("Still there", same, b),
                          ("Found on newly checked pages", first, b), ("Unknown", unknown, a)):
        if not ks:
            continue
        print(f"\n## {name}\n")
        groups = {}
        for k in ks:
            groups.setdefault(src[k], []).append(k[1])
        for (sev, msg), urls in sorted(groups.items(), key=lambda g: (order[g[0][0]], -len(g[1]))):
            print(f"- [{sev}] {msg} {len(urls)} page{'s' if len(urls) > 1 else ''}: {', '.join(sorted(urls)[:4])}"
                  + (f" and {len(urls) - 4} more" if len(urls) > 4 else ""))
    print("\nA fixed check doesn't prove a ranking change. A different plugin version can also add or drop checks.")


if __name__ == "__main__":
    main()
