---
name: x-quote
description: Write a quote post that adds a headline to somebody else's post: agree and extend, correct with evidence, or translate for your audience, in one line that stands alone. Use when the user wants to react to a post, join a debate, or curate with a point of view.
---

# x-quote

A quote post spends two reputations at once: yours and the quoted account's. This skill writes the line above the evidence so it adds something the original did not say - a verdict, a missing case, a translation for your niche - and never merely repeats or dunks.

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

- The post being quoted, pasted by the user, with its author
- Your honest position: agree, extend, correct, or translate
- The evidence or experience behind that position
- The relationship: peer, larger account, smaller account, stranger

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the quoted post as its author meant it. If your line needs a strawman version, there is no quote post here.
2. Pick the move: agree and extend with your case, correct with evidence, or translate the point for your audience's situation. One move per quote.
3. Write the headline line to stand alone at 280 characters. It is read first, quoted onward, and judged without the original open.
4. Check the power balance. Quoting a much smaller account to dunk is banned by prohibited-claims.md; quoting up requires adding value, not borrowing reach.
5. Lint and score with tools/caption_linter.py and tools/content_scorer.py --type quote. Then write the reply you will post under your own quote if the author answers.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The quote line, ready to paste, with character count
- The move chosen and the evidence behind it
- The follow-up reply drafted for the author's likely answer
- Credit check: the original author is named fairly, not buried

## Example

Quoted post claims daily posting is the only growth path. Quote line: 'Daily posting grew my account and starved my pipeline. Replies to buyers did the opposite. Volume is a strategy for selling attention, not trust.'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Repeating the quoted post in your own words and calling it a take
- Dunking on a smaller account for the home crowd
- A headline that misrepresents the post beneath it
- Tagging extra accounts to borrow their audiences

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
