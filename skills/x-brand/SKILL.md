---
name: x-brand
description: Set or repair the account's brand in brand memory: position, voice, pillars and proof, kept consistent across posts, replies and Spaces. Use when the account sounds like several people, is repositioning, or brand memory is still placeholders.
---

# x-brand

Brand on X is what a reader predicts you will say before you say it. This skill writes that prediction down - position, voice, pillars, proof - into brand memory, so every other skill stops improvising it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `x-core` instead of writing around the gap.

## Inputs

- What the account is for, and for whom
- Posts that sound right and posts that sound wrong
- Offers and proof from products.md
- What the account refuses to do, from prohibited-claims.md

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Interview in one batched round: identity, audience, offer, one piece of proof, one refusal. Write answers into the brand memory files, not into chat memory.
2. State the position in one sentence: for whom, against what alternative, by what difference. Test it against the last five posts.
3. Define voice by contrast: words never said, signature phrases, rhythm, how arguments are handled in replies.
4. Set three to five pillars with the mix, and attach series to pillars where they exist.
5. Audit recent posts and replies against the written brand. Name drift honestly; drift is data about which file is wrong.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Updated brand memory files, placeholders replaced
- Position sentence and voice definition
- Pillars with mix and series attached
- Drift audit of recent posts and replies

## Example

Position: 'For freelancers who hate chasing payment, against generic business advice, by fixing the exact contract and invoice lines that cause the chase.' Voice: dry, specific, no hype words, concedes fast in replies.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Brand defined as adjectives instead of decisions
- Voice written aspirationally, not as the user talks
- Pillars so broad any post fits
- Updating files without auditing recent posts against them

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/identity.md          who is speaking
shared/brand-memory/voice.md             how they talk
shared/brand-memory/positioning.md       the position, allowed claims
shared/brand-memory/content-pillars.md   pillars and the mix
shared/templates/output-receipt.md       the block to print
```
