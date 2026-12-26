---
name: x-profile
description: Audit an X profile against a weighted rubric - avatar, display name, bio promise and proof, link, pinned post, replies tab - and rank the repairs. Use when the user wants a better bio, a pinned post choice, or to know why profile visits do not become follows.
---

# x-profile

A profile visit is a decision made in seconds: avatar, name, bio, pinned post, replies. This skill scores that decision surface against a rubric and ranks repairs by what a stranger actually sees first.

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

- Current avatar, display name, bio, link and pinned post, pasted or described
- Recent replies, or permission to judge from supplied examples
- Positioning and audience from brand memory
- What a follow should lead to: the offer or the next step

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score each rubric item in shared/knowledge/profile_rubric.json from the stranger's view, not the owner's intention.
2. Rewrite the bio as promise plus proof plus who it is for, inside the limit, in searchable plain language.
3. Choose or draft the pinned post as proof of the bio: the thread, result or story that demonstrates the promise with evidence.
4. Audit the replies tab. Filler and dunks there undo a good bio; name the pattern and the replacement habit.
5. Rank repairs by weight and effort, fix the top one in the draft, and leave the rest as a list with owners.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rubric scores with the weakest item named
- Rewritten bio and display name options
- Pinned post choice or draft
- Ranked repair list

## Example

Bio before: 'Consultant | Helping businesses grow | DM for collabs'. After: 'I fix invoice and contract clauses for freelancers. The template 40 clients actually read. Start with the pinned thread.' Pinned post becomes the clause thread, not the launch announcement.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A bio of adjectives with no promise or proof
- Pinned announcement instead of pinned evidence
- Keyword-stuffed display name nobody can read
- Judging the profile as the owner instead of a stranger

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json     the profile checks
shared/brand-memory/positioning.md       position and allowed claims
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
