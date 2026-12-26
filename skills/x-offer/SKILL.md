---
name: x-offer
description: Write offer, affiliate and launch posts for X with disclosure and without promises: proof first, price exact, link earned, one ask. Use when the user wants to sell, mention an affiliate product, or plan monetization honestly.
---

# x-offer

Selling on X works when the account has been useful in public and the offer post reads like the same person. This skill writes the proof-led version: the problem shown, the offer stated exactly from products.md, disclosure in plain words, and no result promised that the user cannot defend.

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

- The offer exactly as written in products.md, price included
- Proof: your results, cases, or the work itself
- Disclosure wording for affiliate or sponsored posts
- Where the link goes and what the first screen says

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Lead with proof or the problem, not the announcement. A post that opens 'excited to announce' has already lost the timeline.
2. State the offer exactly: name, price, who it is not for. Anything not in products.md does not get invented to fill the post.
3. Disclose affiliate and sponsored relationships in the post itself, in the wording from products.md, before the link.
4. One ask: click, reply for details, or bookmark for later. Price and deadline pressure only if both are real.
5. Score with --type post and check conversion honestly. If the account has no proof yet, the honest output is a proof-building plan, not a launch post.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Offer post with character count and disclosure line
- Proof used, and its source in brand memory
- The one ask and the link path
- What is not claimed, stated plainly

## Example

'The clause template from the pinned thread is now a paid pack: 12 clauses, the invoice layout, the chase email. Price is on the page, link in bio. Not for agencies - it is built for solo freelancers.' Disclosure added if any part is affiliate.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Inventing a price, bonus, deadline or result
- Disclosure buried after the link or in a reply
- Launch posts from an account with no public proof
- Promising income, growth or outcomes

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/products.md          offers, prices, disclosure
shared/brand-memory/prohibited-claims.md what may not be claimed
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
