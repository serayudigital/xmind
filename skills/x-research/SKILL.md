---
name: x-research
description: Research the niche from posts the user collected by hand - Lists, bookmarks, screenshots - ranked by outlier against each author's own baseline. Use when the user wants to know what is working, study competitors, or build a swipe file without scraping.
---

# x-research

Research on X starts with Lists and bookmarks, not scrapers. This skill turns posts the user collected into decisions: which formats overperform for their authors, which first lines keep recurring, and what gap nobody in the niche is filling.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `x-core` instead of writing around the gap.

## Inputs

- Collected posts as a TSV: author, format, first line, views, likes, replies, reposts, bookmarks
- The question the research must answer
- Competitors from competitors.md to compare against
- Date range the collection covers

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Build the collection honestly: private Lists of niche accounts, bookmarks saved while reading, numbers copied from analytics or the post itself. No scraping, no automation.
2. Rank with tools/swipe.py, which compares each post to its own author's median, so a small account's outlier is not buried under a large account's average.
3. Read the outliers for shape, not wording: first line type, format, evidence used, ask made. Steal shapes, write your own lines.
4. Name the gap: the topic, format or audience the collected posts keep missing, checked against the pillars.
5. Write findings back into competitors.md and the hook bank, with links, so the next research round starts from record instead of memory.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked swipe file with outlier scores
- Format and first line patterns, with examples linked
- The gap worth owning, stated plainly
- Updates for competitors.md and hook-bank.md

## Example

Thirty collected posts from six niche accounts. The outliers are not the biggest account's threads but a smaller account's teardown posts with screenshots. Finding: evidence posts beat opinion posts in this niche; the gap is teardowns for beginners.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Comparing raw views across accounts of different sizes
- Copying a first line instead of learning its shape
- Research with no question, producing trivia
- Any scraping or automated collection, however it is dressed

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/swipe.py                           the ranked research file
shared/brand-memory/competitors.md       the shortlist and gaps
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
