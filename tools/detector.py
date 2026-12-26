#!/usr/bin/env python3
"""Report the AI fingerprints in an X draft, without rewriting it.

Counts stock phrases, slop words, sentence rhythm uniformity and
hedging. Optionally compares two drafts. A flag is a prompt to
rewrite in your voice, not a verdict on authorship.

Usage:
    python3 tools/detector.py draft.txt
    python3 tools/detector.py draft.txt other.txt
"""
import argparse
import json
import os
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

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LEXICON = os.path.join(REPO, "shared", "knowledge", "slop.json")
HEDGES = ("perhaps", "maybe", "arguably", "generally", "typically",
          "often", "sometimes", "might", "could potentially")

def load_lexicon(path=DEFAULT_LEXICON):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def detect(text, lexicon):
    low = text.lower()
    stock = [p for p in lexicon.get("stock_phrases", []) if p in low]
    slop = [w for w in list(lexicon.get("invisible", [])) +
            list(lexicon.get("replacements", {}))
            if re.search(r"\b" + re.escape(w) + r"\b", low)]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    lengths = [len(re.findall(r"[A-Za-z']+", s)) for s in sentences]
    avg = sum(lengths) / len(lengths) if lengths else 0
    spread = (max(lengths) - min(lengths)) if len(lengths) > 1 else 0
    hedges = sum(low.count(h) for h in HEDGES)
    score = min(100, len(stock) * 18 + len(slop) * 8 + hedges * 5 +
                (15 if lengths and spread <= 3 and len(lengths) >= 3
                 else 0))
    return {"score": score, "stock_phrases": stock,
            "slop_words": sorted(set(slop)), "hedges": hedges,
            "sentences": len(sentences),
            "avg_sentence_words": round(avg, 1),
            "sentence_spread": spread,
            "verdict": "generic" if score >= 50 else
                       "some fingerprints" if score >= 20 else "clean"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("compare", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=DEFAULT_LEXICON)
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    lexicon = load_lexicon(args.lexicon)
    result = detect(text, lexicon)
    if args.compare:
        result = {"first": result,
                  "second": detect(read_input(args.compare), lexicon)}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        rows = result.items() if "first" in result else \
            [("draft", result)]
        for name, r in rows:
            print("%s: %d/100 %s" % (name, r["score"], r["verdict"]))
            if r["stock_phrases"]:
                print("  stock: %s" % ", ".join(r["stock_phrases"]))
            if r["slop_words"]:
                print("  slop: %s" % ", ".join(r["slop_words"]))
            print("  sentences: %d, avg %.1f words, spread %d, "
                  "hedges %d" % (r["sentences"],
                                 r["avg_sentence_words"],
                                 r["sentence_spread"], r["hedges"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
