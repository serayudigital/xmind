---
name: x-plan
description: Build an X content plan from the pillars: slots with a format, a first line direction and a reply plan, sized to what the account can actually sustain. Use when the user asks what to post this week, wants a calendar, or is posting reactively and wants a shape.
---

# x-plan

A plan on X is not a grid of posts; it is a rhythm of posting, replying and listening that a real person can sustain. This skill builds the week around the pillars and the account's actual hours, with a first line direction and a reply plan for every slot.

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

- Hours per week the user honestly has for X
- The pillars and mix from content-pillars.md
- Upcoming hooks: launches, events, Spaces, deadlines
- Formats the account can produce: thread, video, long-form, Space

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Start from capacity, not ambition. A plan that needs daily threads from somebody with three hours a week is fiction; write the sustainable version.
2. Assign each slot a pillar, a format and a job. Balance teaching, proof, conversation and offer by the mix in content-pillars.md.
3. Give every slot a first line direction and the evidence it needs, so drafting day is execution, not invention.
4. Schedule reply windows as first-class slots: whose posts, which Communities, how long. On X the replies are half the account.
5. Leave one slot empty for the week's real moment. A plan with no slack gets abandoned by Wednesday.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The week, slot by slot: pillar, format, job, first line direction
- Reply windows with targets from competitors.md and audience.md
- The evidence each slot needs gathered in advance
- The empty slot, and what would earn it

## Example

Three posts (one thread teaching, one proof post, one question), two reply windows in the niche's Communities, one Space reminder, one empty slot. Each post slot names its pillar and the screenshot or number it needs.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A calendar copied from a larger account's volume
- Slots with topics but no first line direction or evidence
- No reply time, as if posts alone build an account
- Planning around income or features the account does not have

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/content-pillars.md   pillars and the mix
shared/templates/content-brief.md        the brief per slot
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
