#!/usr/bin/env python3
"""The AI-fingerprint pass for X drafts.

Replaces slop words and stock phrases from shared/knowledge/slop.json
and reports what it changed. A prompt to rewrite in your voice, not
a disguise: facts, numbers and position are never touched.

Usage:
    python3 tools/humanizer.py draft.txt
    python3 tools/humanizer.py draft.txt --report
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

def load_lexicon(path=DEFAULT_LEXICON):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def humanize(text, lexicon):
    changes = []
    out = text
    for phrase in lexicon.get("stock_phrases", []):
        pattern = re.compile(re.escape(phrase), re.IGNORECASE)
        if pattern.search(out):
            out = pattern.sub("", out)
            changes.append("removed stock phrase: %r" % phrase)
    for word, replacement in lexicon.get("replacements", {}).items():
        pattern = re.compile(r"\b" + re.escape(word) + r"\b",
                             re.IGNORECASE)
        def sub(m, replacement=replacement):
            if m.group(0)[:1].isupper():
                return replacement[:1].upper() + replacement[1:]
            return replacement
        out, n = pattern.subn(sub, out)
        if n:
            changes.append("replaced %r with %r (%d)" % (word,
                                                        replacement, n))
    for word in lexicon.get("invisible", []):
        if re.search(r"\b" + re.escape(word) + r"\b", out,
                     re.IGNORECASE):
            changes.append("flagged invisible word, rewrite by hand: "
                           "%r" % word)
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r" +([,.!?])", r"\1", out)
    out = "\n".join(line.strip() for line in out.splitlines())
    return out.strip(), changes

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("-o", "--out", help="write cleaned text here")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=DEFAULT_LEXICON)
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    cleaned, changes = humanize(text, load_lexicon(args.lexicon))
    if args.json:
        print(json.dumps({"text": cleaned, "changes": changes},
                         indent=2))
        return 0
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(cleaned + "\n")
    else:
        print(cleaned)
    if args.report:
        print("\nChanges:", file=sys.stderr)
        for c in changes or ["none"]:
            print("  - %s" % c, file=sys.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())
