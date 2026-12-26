#!/usr/bin/env python3
"""Lint an X post, reply or quote line against the platform checks.

Checks weighted length (links weigh 23), hashtag and mention
counts, engagement bait, shouting, link context, and whether the
first line can stand alone. READY means no FAIL; WARNs are advice.

Usage:
    python3 tools/caption_linter.py post.txt
    python3 tools/caption_linter.py post.txt --keywords "invoice template"
"""
import argparse
import json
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

LIMIT = 280
BAIT = ("like if", "retweet if", "repost if", "follow for follow",
        "comment yes", "let that sink in", "read that again",
        "agree?", "thoughts?")
GREETINGS = ("hi ", "hello", "hey ", "good morning", "good evening",
             "excited to announce", "just sharing", "a thread")

def lint(text, keywords=None, limit=LIMIT):
    keywords = [k.strip().lower() for k in (keywords or []) if k.strip()]
    low = text.lower()
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    first = lines[0] if lines else ""
    length = weighted_length(text.strip())
    checks = []
    def add(name, status, detail):
        checks.append({"check": name, "status": status,
                       "detail": detail})
    if length <= limit:
        add("length", "PASS", "%d of %d weighted characters"
            % (length, limit))
    else:
        add("length", "FAIL", "%d weighted characters, over the %d "
            "limit. Cut, or use a thread or long-form post."
            % (length, limit))
    hashtags = re.findall(r"#\w+", text)
    if len(hashtags) <= 1:
        add("hashtags", "PASS", "%d hashtag(s)" % len(hashtags))
    elif len(hashtags) == 2:
        add("hashtags", "WARN", "Two hashtags. Keep only tags "
            "readers browse or a series owns.")
    else:
        add("hashtags", "FAIL", "%d hashtags. A wall reads as spam; "
            "plain language carries search." % len(hashtags))
    mentions = re.findall(r"@\w+", text)
    if len(mentions) <= 2:
        add("mentions", "PASS", "%d mention(s)" % len(mentions))
    else:
        add("mentions", "WARN", "%d mentions. Tag only accounts "
            "genuinely part of the post." % len(mentions))
    bait = [b for b in BAIT if b in low]
    if bait:
        add("bait", "FAIL", "Engagement bait: %s. Ask a real "
            "question or none." % ", ".join(bait))
    else:
        add("bait", "PASS", "No engagement bait")
    if first.lower().startswith(GREETINGS):
        add("first_line", "WARN", "Greeting or announcement opener. "
            "Start at the payoff's doorstep.")
    elif weighted_length(first) > 200:
        add("first_line", "WARN", "First line runs past one glance. "
            "Cut it or break it.")
    else:
        add("first_line", "PASS", "First line stands alone")
    letters = [c for c in text if c.isalpha()]
    caps = sum(1 for c in letters if c.isupper())
    if letters and caps / len(letters) > 0.5 and len(letters) > 20:
        add("shouting", "WARN", "Mostly capital letters. Lower the "
            "volume; the point should carry it.")
    else:
        add("shouting", "PASS", "Case is readable")
    if URL_RE.search(text):
        before = URL_RE.split(text)[0].strip()
        if len(before) >= 20:
            add("link", "PASS", "Link has context before it")
        else:
            add("link", "WARN", "Say what is behind the link before "
                "the reader decides to tap.")
    else:
        add("link", "PASS", "No link")
    if keywords:
        hits = [k for k in keywords if k in low]
        if hits:
            add("keywords", "PASS", "Search words present: %s"
                % ", ".join(hits))
        else:
            add("keywords", "WARN", "None of the search words appear "
                "as plain language.")
    emoji = len(re.findall(
        r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", text))
    if emoji > 3:
        add("emoji", "WARN", "%d emoji. Let the words carry it."
            % emoji)
    else:
        add("emoji", "PASS", "%d emoji" % emoji)
    if "{{" in text:
        add("placeholder", "FAIL", "Unfilled placeholder. Supply the "
            "real value or cut the sentence.")
    status = "READY"
    if any(c["status"] == "FAIL" for c in checks):
        status = "REVISE"
    return {"status": status, "weighted_length": length,
            "limit": limit, "checks": checks}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--limit", type=int, default=LIMIT,
                    help="character limit, for Premium long-form "
                         "checks")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    result = lint(text, args.keywords.split(","), args.limit)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("%s  (%d of %d weighted characters)"
              % (result["status"], result["weighted_length"],
                 result["limit"]))
        for c in result["checks"]:
            print("  %-4s %-12s %s" % (c["status"], c["check"],
                                       c["detail"]))
    return 1 if result["status"] == "REVISE" else 0

if __name__ == "__main__":
    sys.exit(main())
