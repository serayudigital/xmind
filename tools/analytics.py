#!/usr/bin/env python3
"""Read your own X metrics back as a decision.

Input TSV columns: date, format, first_line, views, likes,
replies, reposts, quotes, bookmarks, clicks, profile_clicks,
follows, and optionally score. Copied by hand from your own
analytics. Rates are per thousand views, formats are compared
inside your account only, and small samples are named as such.

Usage:
    python3 tools/analytics.py posts.tsv
    python3 tools/analytics.py posts.tsv --out report.md
"""
import argparse
import json
import sys

import csv
import io
import re
import statistics
def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()
def read_tsv(text):
    sample = text.strip().splitlines()
    if not sample:
        return []
    delim = "\t" if "\t" in sample[0] else ","
    reader = csv.DictReader(io.StringIO(text), delimiter=delim)
    rows = []
    for row in reader:
        rows.append({(k or "").strip().lower():
                     (v or "").strip() for k, v in row.items()})
    return rows
def num(row, key, default=0.0):
    try:
        return float(str(row.get(key, "")).replace(",", "") or default)
    except ValueError:
        return default

METRICS = ["likes", "replies", "reposts", "quotes", "bookmarks",
           "clicks", "profile_clicks", "follows"]

def rate(row, key):
    views = num(row, "views")
    return round(num(row, key) / views * 1000, 2) if views else 0

def analyze(rows):
    posts = []
    for row in rows:
        item = {"date": row.get("date", ""),
                "format": row.get("format", "?"),
                "first_line": row.get("first_line", ""),
                "views": int(num(row, "views"))}
        for m in METRICS:
            item[m] = int(num(row, m))
            item[m + "_per_1000"] = rate(row, m)
        item["worth_per_1000"] = round(
            item["replies_per_1000"] * 3 +
            item["bookmarks_per_1000"] * 3 +
            item["quotes_per_1000"] * 2 +
            item["reposts_per_1000"] * 2 +
            item["likes_per_1000"], 2)
        if row.get("score"):
            item["score"] = num(row, "score")
        posts.append(item)
    formats = {}
    for p in posts:
        formats.setdefault(p["format"], []).append(p)
    format_rows = []
    for fmt, items in formats.items():
        row = {"format": fmt, "posts": len(items),
               "median_views": int(statistics.median(
                   [p["views"] for p in items]))}
        for m in METRICS:
            row[m + "_per_1000"] = round(statistics.median(
                [p[m + "_per_1000"] for p in items]), 2)
        row["worth_per_1000"] = round(statistics.median(
            [p["worth_per_1000"] for p in items]), 2)
        row["small_sample"] = len(items) < 10
        format_rows.append(row)
    format_rows.sort(key=lambda r: -r["worth_per_1000"])
    ranked = sorted(posts, key=lambda p: -p["worth_per_1000"])
    levers = {}
    for m in ("replies", "bookmarks", "quotes", "reposts",
              "profile_clicks"):
        levers[m] = round(statistics.median(
            [p[m + "_per_1000"] for p in posts]), 2) if posts else 0
    weakest_lever = min(levers, key=levers.get) if levers else None
    scored = [p for p in posts if "score" in p]
    score_read = None
    if len(scored) >= 6:
        high = [p["worth_per_1000"] for p in scored
                if p["score"] >= 70]
        low = [p["worth_per_1000"] for p in scored
               if p["score"] < 70]
        if high and low:
            score_read = {
                "scored_posts": len(scored),
                "high_score_median_worth": round(
                    statistics.median(high), 2),
                "low_score_median_worth": round(
                    statistics.median(low), 2),
                "scores_paid_off": statistics.median(high) >
                                   statistics.median(low)}
    best_format = format_rows[0]["format"] if format_rows else None
    recommendation = None
    if best_format:
        recommendation = ("Make the next anchor piece a %s; it earns "
                          "the most worth per thousand views on this "
                          "account. Work the weakest lever next: %s."
                          % (best_format, weakest_lever))
    return {"posts": ranked, "formats": format_rows,
            "count": len(posts), "levers_per_1000": levers,
            "weakest_lever": weakest_lever,
            "score_read": score_read,
            "recommendation": recommendation}

def to_markdown(result):
    lines = ["# X analytics read", "",
             "Rates are per thousand views, compared inside this "
             "account only.", "",
             "| Format | Posts | Median views | Replies | "
             "Bookmarks | Worth |",
             "| --- | --- | --- | --- | --- | --- |"]
    for f in result["formats"]:
        lines.append("| %s | %d | %d | %.2f | %.2f | %.2f |"
                     % (f["format"], f["posts"], f["median_views"],
                        f["replies_per_1000"],
                        f["bookmarks_per_1000"],
                        f["worth_per_1000"]))
    lines += ["", "Weakest lever: %s" % result["weakest_lever"],
              "", "Recommendation: %s" % result["recommendation"], ""]
    return "\n".join(lines)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--out", help="also write the report here")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    rows = read_tsv(read_input(args.input))
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    result = analyze(rows)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(to_markdown(result))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for f in result["formats"]:
            print("%-9s %2d posts  median %6d views  replies %.2f  "
                  "bookmarks %.2f  worth %.2f%s"
                  % (f["format"], f["posts"], f["median_views"],
                     f["replies_per_1000"], f["bookmarks_per_1000"],
                     f["worth_per_1000"],
                     "  (small sample)" if f["small_sample"] else ""))
        print("Weakest lever: %s" % result["weakest_lever"])
        if result["score_read"]:
            print("Scores paid off on this account: %s"
                  % result["score_read"]["scores_paid_off"])
        print("Recommendation: %s" % result["recommendation"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
