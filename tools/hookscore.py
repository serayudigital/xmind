#!/usr/bin/env python3
"""Rank first lines for X on five properties.

Properties: promise, specificity, curiosity, brevity, honesty of
shape. Classification uses shared/knowledge/hooks.json. Scores
estimate quality against written criteria; they do not predict
views or replies.

Usage:
    python3 tools/hookscore.py hooks.txt
    python3 tools/hookscore.py --hook "I charged for the formatting."
"""
import argparse
import json
import os
import sys

import re
URL_RE = re.compile(r"https?://\S+|www\.\S+")
def weighted_length(text):
    """X weighs links at a fixed length; approximate it at 23."""
    total = 0
    pos = 0
    for m in URL_RE.finditer(text):
        total += len(text[pos:m.start()]) + 23
        pos = m.end()
    total += len(text[pos:])
    return total
def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_HOOKS = os.path.join(REPO, "shared", "knowledge", "hooks.json")
GREETINGS = ("hi ", "hello", "hey ", "good morning", "excited to",
             "just sharing", "a thread", "hot take",
             "unpopular opinion")
CURIOSITY = ("but", "instead", "stopped", "failed", "mistake",
             "never", "wrong", "secret", "nobody")
CONCRETE = ("template", "clause", "invoice", "contract", "price",
            "client", "example", "step", "checklist", "screenshot",
            "hour", "week", "cost")

def classify(line):
    low = line.lower()
    if re.search(r"\b(paid|charged|cost|lost|wasted)\b", low):
        return "cost"
    if re.search(r"\b(failed|does not work|doesn't work|wrong)\b", low):
        return "contradiction"
    if re.search(r"\d", line):
        return "number"
    if low.startswith(("i stopped", "i quit", "i no longer")):
        return "confession"
    if "that is when" in low or "that's when" in low:
        return "scene"
    if line.strip().endswith("?"):
        return "question"
    return "claim"

def score_hook(line):
    low = line.lower()
    length = weighted_length(line)
    promise = 45 + (25 if length <= 140 else 0) + \
        (20 if any(c in low for c in CONCRETE) else 0) - \
        (45 if low.startswith(GREETINGS) else 0)
    specificity = 25 + (45 if re.search(r"\d", line) else 0) + \
        min(30, sum(10 for c in CONCRETE if c in low))
    curiosity = 40 + (30 if "?" in line else 0) + \
        (25 if any(c in low for c in CURIOSITY) else 0)
    brevity = 95 if length <= 100 else 75 if length <= 160 else \
        50 if length <= 280 else 15
    honesty = 80 - (35 if any(b in low for b in
                              ("secret nobody", "guaranteed",
                               "you won't believe")) else 0)
    parts = {"promise": promise, "specificity": specificity,
             "curiosity": curiosity, "brevity": brevity,
             "honesty": honesty}
    parts = {k: max(0, min(100, round(v))) for k, v in parts.items()}
    total = round(parts["promise"] * 0.30 +
                  parts["specificity"] * 0.25 +
                  parts["curiosity"] * 0.20 +
                  parts["brevity"] * 0.15 +
                  parts["honesty"] * 0.10, 1)
    weakest = min(parts, key=parts.get)
    return {"hook": line, "score": total, "type": classify(line),
            "weighted_length": length, "parts": parts,
            "weakest": weakest}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-",
                    help="file with one hook per line, or - for stdin")
    ap.add_argument("--hook", help="score a single hook")
    ap.add_argument("--hooks", default=DEFAULT_HOOKS)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.hook:
        lines = [args.hook]
    else:
        lines = [l.strip() for l in read_input(args.input).splitlines()
                 if l.strip()]
    if not lines:
        print("No hooks.", file=sys.stderr)
        return 2
    ranked = sorted((score_hook(l) for l in lines),
                    key=lambda r: -r["score"])
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%5.1f  %-13s weakest=%-11s %s"
                  % (r["score"], r["type"], r["weakest"], r["hook"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
