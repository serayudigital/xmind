---
name: x-longform
description: Write a Premium long-form post or Article for X: an essay opening with tension and stakes, sections that escalate, and a timeline post that honestly introduces it. Use when the user has Premium and an idea that deserves essay length instead of a chain.
---

# x-longform

Long-form on X is read like an essay by people who arrived from a timeline. This skill writes the essay and the post that introduces it as two different pieces of writing: the essay earns the read, the introducing post earns the tap without overselling what is inside.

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

- Confirmation the account has Premium, from identity.md
- The argument in one sentence, and the objection it must survive
- The evidence: your data, cases, or worked examples
- What the reader does differently after reading

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check identity.md for Premium. Without it, route the idea to x-thread; do not draft long-form the account cannot publish.
2. Open with tension, not background: the claim, the stakes, and why this account is the one to resolve it. Background goes after the reader cares.
3. Structure as escalation: claim, evidence, the strongest objection conceded fairly, the mechanism, the implication. Headings only where a scanning reader needs a handrail.
4. Write the introducing timeline post separately with x-post discipline: one promise the essay actually keeps, inside 280 characters, no 'I wrote about' announcement.
5. Score the essay with tools/content_scorer.py --type longform and lint the introducing post. Fix the weakest component in each.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The essay, section by section, ready to paste
- The introducing post with its character count
- The objection conceded, and where
- The one ask at the end of the essay, named

## Example

Essay opening: 'Daily posting is advice for accounts that sell attention. Consultants sell trust, and trust is built in replies.' Sections concede where volume works, show the user's own reply-to-client path, and close with the weekly shape that replaced daily posts.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Drafting long-form for an account without Premium
- An introducing post that promises more than the essay delivers
- Background first, tension on page two
- A thread pasted into long-form without rewriting for essay reading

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
