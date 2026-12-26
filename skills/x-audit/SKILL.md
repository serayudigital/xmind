---
name: x-audit
description: Diagnose account performance and content from the user's own numbers and posts: which formats earn replies and bookmarks, where the profile leaks follows, and the ranked repairs. Use when the user asks why posts flop or wants an honest account review.
---

# x-audit

An audit separates three different problems that feel identical: weak first lines, wrong audience, and a profile that leaks the follows posts earn. This skill diagnoses from the user's own rows and posts, and ranks repairs instead of listing complaints.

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

- Post metrics by hand: format, first line, views, likes, replies, reposts, bookmarks, follows
- Profile surfaces: bio, pinned post, replies tab
- The goal the account is actually for
- Time period the numbers cover

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the supplied rows. Read replies and bookmarks per thousand views before views.
2. Compare formats inside the account only. A thread and a reply do different jobs; judge each against its job.
3. Audit the profile with x-profile's rubric to find the leak between profile clicks and follows.
4. Read the weakest first lines against the strongest. The pattern is usually visible in the user's own words.
5. Rank repairs: the one change with the largest expected effect on the stated goal, then the rest. No algorithm folklore as diagnosis.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Diagnosis by format, from the user's rows
- Profile leak, named with rubric evidence
- First line pattern: strongest versus weakest
- Ranked repairs with the first one drafted

## Example

Thread posts earn bookmarks but few replies; single posts earn replies but no profile clicks; bio promises consulting while pinned post announces a course. Repair one: pinned proof thread. Repair two: end threads with a genuine question.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Diagnosing from views alone
- Comparing against another account's numbers
- Blaming distribution with no evidence
- A list of complaints with no ranked first repair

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
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
