#!/usr/bin/env python3
"""The seven-dimension score for an X draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the hook. Optional lines
"Visual: ..." and "Opening: ..." are read as those parts; the rest
is the post, thread, or script body.

Scores estimate quality against written criteria. They do not predict
views, replies, or distribution.

Usage:
    python3 tools/content_scorer.py draft.txt --type post --keywords "invoice template,payment clause"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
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
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["post", "thread", "longform", "quote", "reply", "video",
         "space", "poll", "generic"]
LIMITED = {"post", "quote", "reply", "poll"}
LIMIT = 280

FIXES = {
    "promise": "Rewrite the first line as one promise a stranger "
               "understands in a fast timeline: who, what changes, cost.",
    "specificity": "Add the concrete thing: a number you own, a name, "
                   "or the exact object. Abstract first lines score "
                   "zero here.",
    "curiosity": "Open a gap the piece closes: name the mistake or the "
                 "missing piece without hiding the topic.",
    "brevity": "Cut the first line to one glance. Move detail into the "
               "body; the hook competes with the next post.",
    "honesty": "The body must deliver the first line's promise in its "
               "own words. Align the hook with what the piece does.",
    "value": "Add the thing only this piece gives: a demonstration, a "
             "number, a worked example.",
    "clarity": "One idea, shorter sentences. A stranger should be able "
               "to repeat it back after one read.",
    "originality": "Put the thing only you can say in it: your number, "
                   "your mistake, your position.",
    "density": "Cut filler. At 280 characters every word is visible; "
               "keep the ones carrying fact or voice.",
    "opening": "Cut the greeting and announcement. The first post "
               "confirms the promise and opens the first loop.",
    "pacing": "Each post must add a fact, turn or example. Merge or "
              "cut posts that only transition.",
    "open_loops": "Name something early that resolves later, and make "
                  "sure every loop closes before the final post.",
    "payoff": "Deliver the promised thing visibly before the end, in "
              "the form the first line promised.",
    "discussion": "Take a point of view somebody would argue with "
                  "fairly, and ask the one question that invites it.",
    "relevance": "Aim at the stated audience, not everyone on X. Name "
                 "their situation in the first two lines.",
    "interaction": "One primary ask, matched to the job: reply, "
                   "bookmark, repost, follow, or click.",
    "shareability": "Give readers a line they can quote to say "
                    "something about themselves.",
    "keyword": "Put the words readers type into X search in the first "
               "line, as a natural sentence.",
    "topic_relevance": "Answer what the searcher typed, in the words "
                       "they typed it.",
    "discoverability": "Move the searchable words early, where a "
                       "scanning reader sees them too.",
    "naturalness": "At most one or two hashtags readers browse. Cut "
                   "the wall; plain language carries search.",
    "voice": "Match voice.md: pace, contractions, register, words "
             "used and avoided.",
    "consistency": "Make it sound like the same account as the last "
                   "five posts and replies.",
    "positioning": "Reinforce the stated position instead of drifting "
                   "with the day's trend.",
    "claims_safety": "Remove any claim outside the allowed set and "
                     "any number you cannot source.",
    "cta": "Name one clear next step that matches the post's job.",
    "intent": "Write for a deciding reader: proof, price honesty, "
              "who it is not for.",
    "audience_fit": "Fit the ask to this segment at this account size.",
    "path": "Make the next step frictionless: profile link, pinned "
            "post, or a reply, named plainly.",
}

GREETINGS = ("hi ", "hello", "hey ", "good morning", "good evening",
             "excited to announce", "just sharing", "a thread",
             "hot take", "unpopular opinion")
BAIT = ("like if", "retweet if", "repost if", "follow for follow",
        "comment yes", "agree?", "thoughts?", "let that sink in",
        "read that again")
ASKS = ("reply", "bookmark", "repost", "retweet", "follow", "click",
        "link in bio", "dm me", "sign up", "join", "download",
        "what ", "which ", "how ", "when ", "where ", "why ")

def parse_brand(brand_dir):
    out = {"never": [], "prohibited": [], "signature": []}
    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]
    grab("voice.md", "Words I would never say out loud", "never")
    grab("voice.md", "Signature phrases", "signature")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out

def signals(text, first, keywords):
    low = text.lower()
    words = re.findall(r"[A-Za-z']+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    avg_sent = (len(words) / len(sentences)) if sentences else 99
    asks = sum(1 for a in ASKS if a in low)
    hashtags = len(re.findall(r"#\w+", text))
    return {
        "words": len(words), "avg_sent": avg_sent, "asks": asks,
        "hashtags": hashtags,
        "has_number": bool(re.search(r"\d", text)),
        "first_number": bool(re.search(r"\d", first)),
        "question": "?" in text,
        "first_question": "?" in first,
        "keyword_hits": sum(1 for k in keywords if k and k in low),
        "keyword_first": sum(1 for k in keywords
                             if k and k in first.lower()),
        "greeting": first.lower().startswith(GREETINGS),
        "bait": any(b in low for b in BAIT),
        "first_len": weighted_length(first),
        "total_len": weighted_length(text.strip()),
        "lines": len([l for l in text.splitlines() if l.strip()]),
        "concrete": len(re.findall(
            r"\b(template|clause|invoice|contract|price|client|"
            r"example|step|checklist|screenshot|result|mistake|"
            r"cost|hour|week|day|name|link)\b", low)),
    }

def component_score(name, sig, dtype):
    s = sig
    if name == "promise":
        v = 45 + (25 if s["first_len"] <= 140 else 0) + \
            (20 if s["concrete"] else 0) - (40 if s["greeting"] else 0)
    elif name == "specificity":
        v = 25 + (45 if s["first_number"] else 0) + \
            min(30, s["concrete"] * 10)
    elif name == "curiosity":
        v = 40 + (30 if s["first_question"] else 0) + \
            (20 if any(w in s["low"] for w in
                       ("but", "instead", "stopped", "failed",
                        "mistake", "never")) else 0)
    elif name == "brevity":
        v = 95 if s["first_len"] <= 100 else 75 if s["first_len"] <= 160 \
            else 50 if s["first_len"] <= 280 else 20
    elif name == "honesty":
        v = 70 + (20 if s["keyword_hits"] else 0) - \
            (30 if s["bait"] else 0)
    elif name == "value":
        v = 35 + min(40, s["concrete"] * 10) + \
            (25 if s["has_number"] else 0)
    elif name == "clarity":
        v = 90 if s["avg_sent"] <= 16 else 70 if s["avg_sent"] <= 22 \
            else 45
    elif name == "originality":
        v = 40 + (30 if s["has_number"] else 0) + \
            (20 if any(w in s["low"] for w in
                       ("i ", "my ", "we ")) else 0)
    elif name == "density":
        ratio = s["words"] / max(1, s["lines"])
        v = 80 if 4 <= ratio <= 22 else 55
        if dtype in LIMITED and s["total_len"] > LIMIT:
            v -= 35
    elif name == "opening":
        v = 85 - (45 if s["greeting"] else 0)
    elif name == "pacing":
        v = 75 if s["lines"] >= 3 else 50
    elif name == "open_loops":
        v = 45 + (30 if s["question"] else 0) + \
            (15 if s["lines"] >= 4 else 0)
    elif name == "payoff":
        v = 50 + (25 if s["concrete"] else 0) + \
            (15 if s["asks"] else 0)
    elif name == "discussion":
        v = 40 + (35 if s["question"] else 0) + \
            (15 if any(w in s["low"] for w in
                       ("wrong", "instead", "stop", "never")) else 0)
    elif name == "relevance":
        v = 50 + (30 if s["keyword_hits"] else 0) + \
            min(20, s["concrete"] * 5)
    elif name == "interaction":
        v = 85 if s["asks"] == 1 else 65 if s["asks"] == 2 else \
            35 if s["asks"] == 0 else 45
        if s["bait"]:
            v -= 30
    elif name == "shareability":
        v = 45 + (25 if s["first_len"] <= 140 else 0) + \
            (20 if s["has_number"] else 0)
    elif name == "keyword":
        v = 30 + min(60, s["keyword_hits"] * 30)
    elif name == "topic_relevance":
        v = 40 + min(50, s["keyword_hits"] * 25)
    elif name == "discoverability":
        v = 35 + min(55, s["keyword_first"] * 35)
    elif name == "naturalness":
        v = 90 if s["hashtags"] <= 1 else 70 if s["hashtags"] == 2 \
            else 30
    elif name == "voice":
        v = 70
    elif name == "consistency":
        v = 70
    elif name == "positioning":
        v = 55 + (25 if s["keyword_hits"] else 0)
    elif name == "claims_safety":
        v = 90
    elif name == "cta":
        v = 85 if s["asks"] >= 1 else 20
    elif name == "intent":
        v = 45 + (30 if s["concrete"] else 0) + \
            (15 if s["has_number"] else 0)
    elif name == "audience_fit":
        v = 55 + (25 if s["keyword_hits"] else 0)
    elif name == "path":
        v = 40 + (40 if any(w in s["low"] for w in
                            ("link", "pinned", "reply", "bio")) else 0)
    else:
        v = 50
    return max(0, min(100, round(v)))

def score(text, dtype="post", keywords=None, dims=None, brand=None):
    keywords = [k.strip().lower() for k in (keywords or []) if k.strip()]
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    first = lines[0] if lines else ""
    sig = signals(text, first, keywords)
    sig["low"] = text.lower()
    brand = brand or {"never": [], "prohibited": [], "signature": []}
    fails, warns = [], []
    if "{{" in text:
        fails.append("Unfilled placeholder. Ask the user for the real "
                     "value, or cut the sentence.")
    for phrase in brand["prohibited"]:
        if phrase and phrase in sig["low"]:
            fails.append("Prohibited claim: %r. Remove it." % phrase)
    for word in brand["never"]:
        if word and re.search(r"\b" + re.escape(word) + r"\b",
                              sig["low"]):
            fails.append("Off-limits word: %r." % word)
    if dtype in LIMITED and sig["total_len"] > LIMIT:
        fails.append("Over the 280-character limit (%d weighted). Cut, "
                     "or move it to a thread or long-form post."
                     % sig["total_len"])
    if sig["greeting"]:
        warns.append("Greeting or announcement opener. Start at the "
                     "payoff's doorstep.")
    if sig["hashtags"] > 2:
        warns.append("More than two hashtags. Cut the wall.")
    if sig["bait"]:
        warns.append("Engagement bait detected. Ask a real question "
                     "or none.")
    dimensions = {}
    overall = 0.0
    weakest = None
    for dname, spec in dims["scores"].items():
        comps = {}
        dscore = 0.0
        for cname, cspec in spec["components"].items():
            value = component_score(cname, sig, dtype)
            if cname == "claims_safety" and fails:
                value = 0
            if cname == "voice" and brand["signature"] and \
                    any(p in sig["low"] for p in brand["signature"]):
                value = min(100, value + 15)
            comps[cname] = {"label": cspec["label"], "score": value,
                            "weight": cspec["weight"]}
            dscore += value * cspec["weight"]
            if weakest is None or value < weakest["score"]:
                weakest = {"dimension": dname, "component": cname,
                           "label": cspec["label"], "score": value,
                           "fix": FIXES.get(cname, "Rewrite this "
                                            "component.")}
        dimensions[dname] = {"label": spec["label"],
                             "score": round(dscore, 1),
                             "weight": spec["weight"],
                             "components": comps}
        overall += dscore * spec["weight"]
    overall = round(overall, 1)
    verdict = "WEAK"
    for name, rule in sorted(dims["verdicts"].items(),
                             key=lambda kv: -kv[1]["min"]):
        if overall >= rule["min"]:
            verdict = name
            break
    return {"type": dtype, "overall": overall, "verdict": verdict,
            "weighted_length": sig["total_len"],
            "dimensions": dimensions, "weakest": weakest,
            "fails": fails, "warns": warns}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-",
                    help="draft file, or - for stdin")
    ap.add_argument("--type", default="post", choices=TYPES)
    ap.add_argument("--keywords", default="",
                    help="comma-separated search words")
    ap.add_argument("--brand", default=DEFAULT_BRAND)
    ap.add_argument("--dimensions", default=DEFAULT_DIMS)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    dims = json.load(open(args.dimensions, encoding="utf-8"))
    result = score(text, args.type, args.keywords.split(","),
                   dims, parse_brand(args.brand))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Overall: %.1f  %s  (%s, %d weighted characters)"
              % (result["overall"], result["verdict"], result["type"],
                 result["weighted_length"]))
        for dname, d in result["dimensions"].items():
            print("  %-12s %5.1f" % (d["label"], d["score"]))
        w = result["weakest"]
        print("Weakest: %s (%s) %d" % (w["label"], w["dimension"],
                                       w["score"]))
        print("Fix: %s" % w["fix"])
        for f in result["fails"]:
            print("FAIL: %s" % f)
        for f in result["warns"]:
            print("WARN: %s" % f)
    return 1 if result["fails"] else 0

if __name__ == "__main__":
    sys.exit(main())
