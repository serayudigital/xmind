---
name: x-human
description: Run the AI-fingerprint pass over X drafts: stock phrases, rhythm, structure and voice drift, rewritten to sound like the person in voice.md. Use when a draft sounds like AI, reads generic, or could belong to any account in the niche.
---

# x-human

Generic is invisible on X. This skill finds the fingerprints - stock phrases, uniform rhythm, hedged claims, structure nobody talks in - and rewrites toward the specific voice in brand memory, without sanding off the point.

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

- The draft to humanize
- voice.md, including never-say words and signature phrases
- One of the user's own posts that sounds right, as the target
- What must not change: facts, numbers, position

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py for the fingerprint report: stock phrases, slop words, rhythm measures.
2. Cut the stock phrases first. 'Let that sink in' and its cousins say the writer had nothing to add.
3. Fix rhythm: vary sentence length the way voice.md describes, break the uniform three-line structure, let one line be short.
4. Replace abstraction with the user's concrete detail. Human is usually just specific.
5. Run tools/humanizer.py, compare, and keep only changes that sound more like the user - not merely different. Score the result; voice is a brand component.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The rewritten draft, ready to paste
- Fingerprints found and removed, listed
- What was deliberately kept from the original
- Character count after the pass

## Example

Before: 'In today's fast-paced world, leveraging the right invoice template is a game-changer. Let that sink in.' After: 'Clients read one line of your invoice. Most templates bury it. Move it above the total.'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Swapping synonyms while keeping the same generic structure
- Humanizing away the specific detail that made it true
- Adding slang the voice file never uses
- Treating the detector score as a verdict instead of a prompt

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/detector.py                        the AI-fingerprint report
tools/humanizer.py                       the AI-fingerprint pass
shared/knowledge/slop.json               the words that read as AI
shared/brand-memory/voice.md             how this account talks
shared/templates/output-receipt.md       the block to print
```
