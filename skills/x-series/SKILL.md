---
name: x-series
description: Design a named recurring series for X: the promise, the repeatable shape, the series tag if one is earned, and the part order that teaches readers to return. Use when the user wants a weekly thread, a build-in-public log, or a format readers recognize.
---

# x-series

A series turns posting into an appointment. This skill designs the repeatable shape - promise, structure, cadence, naming - so each part is easy to produce, easy to recognize in a timeline, and worth bookmarking as a set.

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

- The pillar the series serves and the promise it repeats
- Cadence the user can sustain for at least eight parts
- Material supply: what feeds part nine when novelty runs out
- Whether a series hashtag or naming pattern fits the niche

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the series promise in one sentence a reader could repeat. If it needs the word 'various', it is not a series yet.
2. Fix the shape: opening line pattern, middle structure, closing ask. Recognition comes from the shape repeating while the material changes.
3. Plan the first four parts before publishing part one, including the weakest part, so the series survives its own novelty.
4. Decide the finding mechanism: a series tag readers browse, a pinned index post, or quote-chaining each part to the last. One mechanism, maintained.
5. Write the retirement rule now: what result or boredom ends the series, so it closes with a final part instead of fading.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Series name, promise and shape
- First four parts outlined with first lines
- Finding mechanism and index plan
- Retirement rule

## Example

'One clause a week': every Monday a contract clause, what it costs, and the replacement line. Same shape, new clause, indexed from the pinned post, retired when the template file runs dry.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A series name with no repeatable shape behind it
- Cadence chosen for ambition instead of material supply
- A series hashtag nobody will ever open
- No index, so part six is invisible to new readers

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/content-pillars.md   pillars and series table
shared/templates/hook-bank.md            first lines already tried
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
