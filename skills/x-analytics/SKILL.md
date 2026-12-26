---
name: x-analytics
description: Read the user's own X metrics back as a decision: rates per thousand views, format comparison, and whether hook scores paid off on this account. Use when the user supplies post numbers and asks what they mean or what to do next.
---

# x-analytics

Numbers copied by hand from analytics become useful when they are compared inside the account: replies and bookmarks per thousand views, format against format, scored drafts against outcomes. This skill does that reading and ends with one recommendation, not a dashboard.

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

- Rows by hand: date, format, first line, views, likes, replies, reposts, quotes, bookmarks, clicks, follows
- Hook or content scores, if drafts were scored
- The decision the reading must inform
- Sample size and period, stated honestly

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the TSV. It computes rates per thousand views and compares formats against the account's own medians.
2. Read worth before reach: replies, bookmarks, quotes, then profile clicks and follows, views last as context.
3. Check whether higher-scored drafts actually earned more on this account. If they did not, say so; the criteria may need editing, and that is a finding.
4. Respect sample size. Under ten posts in a format, describe patterns and refuse conclusions.
5. End with one recommendation for the next post or week, tied to a number in the rows.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rates table by format, from the user's rows
- Strongest and weakest posts, with first lines
- Whether scores predicted anything on this account
- One recommendation, with its evidence

## Example

Across 24 posts, replies earn the most profile clicks per thousand views, threads earn bookmarks, and scored drafts above 70 earned twice the replies of those below. Recommendation: two reply windows before the next thread.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Treating views as the goal instead of the denominator
- Conclusions from three posts
- Benchmarks imported from another niche or account
- A report with no decision at the end

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       your numbers, read back
intelligence/performance/performance-model.json what each metric means
shared/brand-memory/examples/best-content.md your benchmark rows
shared/templates/output-receipt.md       the block to print
```
