#!/usr/bin/env python3
"""Rank collected X posts against each author's own baseline.

Input TSV columns: author, format, first_line, views, likes,
replies, reposts, bookmarks. Collected by hand from Lists and
bookmarks; nothing is scraped. An outlier is a post that beat its
own author's median views, so small accounts are not buried.

Usage:
    python3 tools/swipe.py captured.tsv
    python3 tools/swipe.py captured.tsv --out swipe.md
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

def analyze(rows):
    by_author = {}
    for row in rows:
        by_author.setdefault(row.get("author", "?"), []).append(row)
    medians = {}
    for author, items in by_author.items():
        views = [num(r, "views") for r in items if num(r, "views") > 0]
        medians[author] = statistics.median(views) if views else 0
    ranked = []
    for row in rows:
        views = num(row, "views")
        median = medians.get(row.get("author", "?"), 0)
        outlier = round(views / median, 2) if median else 0
        engagement = (num(row, "likes") + num(row, "replies") * 3 +
                      num(row, "reposts") * 4 +
                      num(row, "bookmarks") * 4)
        ranked.append({
            "author": row.get("author", "?"),
            "format": row.get("format", "?"),
            "first_line": row.get("first_line", ""),
            "views": int(views), "author_median_views": int(median),
            "outlier": outlier,
            "engagement_per_1000_views":
                round(engagement / views * 1000, 1) if views else 0,
            "replies": int(num(row, "replies")),
            "bookmarks": int(num(row, "bookmarks"))})
    ranked.sort(key=lambda r: (-r["outlier"],
                               -r["engagement_per_1000_views"]))
    formats = {}
    for r in ranked:
        formats.setdefault(r["format"], []).append(r["outlier"])
    format_rows = [{"format": f, "posts": len(v),
                    "median_outlier": round(statistics.median(v), 2)}
                   for f, v in formats.items()]
    format_rows.sort(key=lambda r: -r["median_outlier"])
    return {"posts": ranked, "formats": format_rows,
            "authors": len(by_author), "count": len(ranked)}

def to_markdown(result):
    lines = ["# Swipe file", "",
             "Ranked by outlier against each author's own median "
             "views.", "",
             "| Outlier | Author | Format | Views | First line |",
             "| --- | --- | --- | --- | --- |"]
    for r in result["posts"]:
        lines.append("| %.2fx | %s | %s | %d | %s |"
                     % (r["outlier"], r["author"], r["format"],
                        r["views"], r["first_line"]))
    return "\n".join(lines) + "\n"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--out", help="also write the swipe file here")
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
        for r in result["posts"]:
            print("%5.2fx  %-16s %-9s %7d views  %s"
                  % (r["outlier"], r["author"], r["format"],
                     r["views"], r["first_line"][:70]))
        print("\nFormats by median outlier:")
        for f in result["formats"]:
            print("  %-9s %d posts, %.2fx"
                  % (f["format"], f["posts"], f["median_outlier"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
