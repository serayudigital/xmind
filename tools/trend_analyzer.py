#!/usr/bin/env python3
"""Rank trends you collected on X by freshness, momentum, crowding
and pillar fit.

Input TSV columns: trend, type, age_hours, posts_seen, momentum
(1-5, your read), pillar (optional). Collected by hand; nothing
is scraped, and nothing here claims what X will distribute.

Usage:
    python3 tools/trend_analyzer.py trends.tsv --pillars "contracts,invoicing"
"""
import argparse
import json
import math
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

def analyze(rows, pillars=None):
    pillars = [p.strip().lower() for p in (pillars or []) if p.strip()]
    ranked = []
    for row in rows:
        age = num(row, "age_hours")
        seen = num(row, "posts_seen")
        momentum = max(0, min(5, num(row, "momentum")))
        freshness = round(100 * math.exp(-age / 12), 1) if age >= 0 \
            else 0
        crowding = round(min(100, seen * 4), 1)
        text = (row.get("trend", "") + " " +
                row.get("pillar", "")).lower()
        fit = 100 if pillars and any(p in text for p in pillars) \
            else 55 if not pillars else 25
        score = round(freshness * 0.35 + momentum * 20 * 0.30 +
                      (100 - crowding) * 0.20 + fit * 0.15, 1)
        verdict = "join" if score >= 65 else \
            "watch" if score >= 45 else "pass"
        ranked.append({"trend": row.get("trend", ""),
                       "type": row.get("type", "?"),
                       "age_hours": age, "posts_seen": int(seen),
                       "momentum": momentum,
                       "freshness": freshness,
                       "crowding": crowding, "pillar_fit": fit,
                       "score": score, "verdict": verdict})
    ranked.sort(key=lambda r: -r["score"])
    return {"trends": ranked, "count": len(ranked),
            "join_first": ranked[0]["trend"] if ranked and
            ranked[0]["verdict"] == "join" else None}

def to_markdown(result):
    lines = ["# Trend ranking", "",
             "| Score | Verdict | Trend | Type | Age (h) | Seen |",
             "| --- | --- | --- | --- | --- | --- |"]
    for r in result["trends"]:
        lines.append("| %.1f | %s | %s | %s | %.1f | %d |"
                     % (r["score"], r["verdict"], r["trend"],
                        r["type"], r["age_hours"], r["posts_seen"]))
    return "\n".join(lines) + "\n"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-",
                    help="TSV file, or - for stdin")
    ap.add_argument("--pillars", default="",
                    help="comma-separated pillar words")
    ap.add_argument("--out", help="also write the analysis here")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    rows = read_tsv(read_input(args.input))
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    result = analyze(rows, args.pillars.split(","))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(to_markdown(result))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in result["trends"]:
            print("%5.1f  %-5s %-9s %s"
                  % (r["score"], r["verdict"], r["type"], r["trend"]))
        if result["join_first"]:
            print("Join first: %s" % result["join_first"])
        else:
            print("Nothing here earns a post yet.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
