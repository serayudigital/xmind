---
name: x-post
description: Write a single X post inside 280 characters: one idea, a first line that survives being quoted alone, a concrete detail only this account could write, and one ask. Use when the user wants a post, asks what to post today, or has a thought that needs compressing before it is published.
---

# x-post

A post on X is read between strangers, at speed, with the reply button one thumb away and the quote button beside it. This skill writes posts built for that moment: the first line makes a promise, the body pays it inside the limit, and nothing in it needs the profile around it to be fair.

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

- The topic and the one idea the post must land
- The job: conversation, authority, proof, community, or sales - pick one
- Any real detail only the user has: a number, a name, a moment
- Whether the account has Premium, from identity.md - it changes the limit, not the discipline

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write three first lines before writing the post: a cost, a contradiction, and a confession. Score them with tools/hookscore.py and keep the winner. No greeting, no announcement, no 'hot take'.
2. Draft to the limit, then cut. Weighted length is what counts - links weigh less than they look, filler weighs exactly what it looks. Run tools/caption_linter.py and respect the count it reports.
3. Put the searchable words in the first line as plain language. At most one hashtag, and only a tag readers actually browse or a series owns.
4. End with the one ask the job requires: a question a stranger can answer, a bookmark-worthy summary, or nothing at all. A post that ends cleanly beats a post begging for engagement.
5. Score with tools/content_scorer.py --type post. Fix the weakest component, then re-run. If the idea will not fit honestly, hand it to x-thread instead of cramming.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Three scored first lines and the winner
- The post, ready to paste, with its weighted character count
- The one ask, named, or the deliberate decision to have none
- What a quote post of the first line alone would claim - and why it holds

## Example

First line: 'I charged for the formatting, not the work. Four hours a week of it.' Then two lines on the clause that caused it and the template that ended it, closing with: 'What line on your invoice would embarrass you if a client read it closely?'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Starting with a greeting, a date, or an announcement of the topic
- Two ideas and two asks, so the reader answers neither
- A hashtag wall where one plain-language topic belongs
- A first line that is only fair with the thread around it

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
