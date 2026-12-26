#!/usr/bin/env python3
"""Thread and Space pacing for X.

Splits a draft into posts (separated by a line of --- or blank
lines), checks each against the 280 weighted-character limit,
flags transition-only posts, and estimates reading or speaking
time. For a Space run of show, each block is a segment.

Usage:
    python3 tools/beats.py thread.txt
    python3 tools/beats.py space.txt --wpm 130 --target 30
"""
import argparse
import json
import sys

import re
URL_RE = re.compile(r"https?://\S+|www\.\S+")
def weighted_length(text):
    total = 0
    pos = 0
    for m in URL_RE.finditer(text):
        total += len(text[pos:m.start()]) + 23
        pos = m.end()
    return total + len(text[pos:])
def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()

LIMIT = 280
TRANSITIONS = ("next", "then", "also", "and another thing",
               "moving on", "secondly", "furthermore")

def split_posts(text):
    if re.search(r"^---+$", text, re.MULTILINE):
        parts = re.split(r"^---+$", text, flags=re.MULTILINE)
    else:
        parts = re.split(r"\n\s*\n", text)
    return [p.strip() for p in parts if p.strip()]

def analyze(text, wpm=150, target=None):
    posts = split_posts(text)
    rows = []
    total_words = 0
    for i, post in enumerate(posts, 1):
        words = len(re.findall(r"[A-Za-z']+", post))
        total_words += words
        length = weighted_length(post)
        flags = []
        if length > LIMIT:
            flags.append("over 280 weighted characters (%d)" % length)
        if words <= 6 and 1 < i < len(posts):
            flags.append("transition-only post; merge or cut")
        if post.lower().startswith(TRANSITIONS):
            flags.append("opens with a transition, not a fact")
        rows.append({"post": i, "weighted_length": length,
                     "words": words,
                     "seconds": round(words / wpm * 60, 1),
                     "flags": flags,
                     "first_line": post.splitlines()[0][:80]})
    minutes = round(total_words / wpm, 2)
    result = {"posts": rows, "post_count": len(posts),
              "total_words": total_words,
              "reading_minutes": minutes,
              "over_limit": sum(1 for r in rows
                                if r["weighted_length"] > LIMIT)}
    if target:
        result["target_minutes"] = target
        result["fits_target"] = minutes <= target
    return result

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--wpm", type=float, default=150,
                    help="reading or speaking words per minute")
    ap.add_argument("--target", type=float,
                    help="target minutes for a Space or read")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    result = analyze(text, args.wpm, args.target)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in result["posts"]:
            print("Post %d: %d chars, %d words, %.0fs  %s"
                  % (r["post"], r["weighted_length"], r["words"],
                     r["seconds"], r["first_line"]))
            for f in r["flags"]:
                print("    FLAG: %s" % f)
        print("Total: %d posts, %d words, %.2f minutes, %d over "
              "the limit" % (result["post_count"],
                             result["total_words"],
                             result["reading_minutes"],
                             result["over_limit"]))
        if args.target:
            print("Target %.1f minutes: %s"
                  % (args.target,
                     "fits" if result["fits_target"] else "over"))
    return 1 if result["over_limit"] else 0

if __name__ == "__main__":
    sys.exit(main())
