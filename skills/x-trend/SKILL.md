---
name: x-trend
description: Judge whether to join an X trend or breaking moment: type, decay, crowding in the niche, pillar fit, and the honest version only this account can post. Use when something is moving fast and the user wants a take before the moment passes.
---

# x-trend

X rewards speed and punishes being wrong in public. This skill slows the decision down by exactly one minute: what kind of trend this is, how crowded the niche already is, whether the pillars give a real angle, and what fact this account can add that the timeline does not have.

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

- The trend or moment, described with when the user first saw it
- Posts already collected from the niche, if any
- The user's real position or evidence on the topic
- The pillars it would have to fit

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Classify the trend: breaking news, format, topic argument, or meme. Each has a different clock and a different risk.
2. Check crowding from collected posts, not vibes. If every account in the niche has posted the same take, the honest version must add a fact or stay silent.
3. Test pillar fit. An angle that needs a costume is not an angle; route it to a reply or let it pass.
4. Verify before posting: source the claim, separate what is known from what is being repeated, and write the version that survives tomorrow's correction.
5. Rank collected trends with tools/trend_analyzer.py when there are several, and post the one with freshness, fit and evidence - or none.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Trend type, decay estimate and crowding read
- The honest angle, or the decision to pass, with reasons
- The draft post if joining, scored and linted
- What would make the post wrong, and the correction plan

## Example

A pricing change in the niche's main tool is breaking. The account's angle is not the news - it is the clause in client contracts that decides who pays. Post names the change, links the source, and adds the contract line.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Posting the take before verifying the fact
- Joining a tragedy or somebody's bad day for reach
- Claiming to know why X distributed a post
- A trend costume over an off-pillar topic

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py                  collected trends, ranked
intelligence/trends/trend-signals.json   what a trend is and how it decays
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
