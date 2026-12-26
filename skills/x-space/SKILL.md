---
name: x-space
description: Plan and host an X Space: a title that earns reminders, guests and roles, a run of show with questions, and the follow-up posts that give the audio a second life. Use when the user wants to host, co-host, or speak in a Space.
---

# x-space

A Space is a live event with an audience that can leave silently at any second. This skill plans it like one: a title naming the question and the guests, roles assigned before going live, a run of show that respects listeners' time, and follow-up posts planned before the room opens.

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

- The topic and the question the Space will actually answer
- Guests, co-hosts and who moderates speakers
- Date, time and timezone, and how long it will run
- What listeners should do afterward

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Title it as a question plus names: who is speaking, what will be settled, who should set a reminder. Vague titles get vague rooms.
2. Assign roles: host keeps time, co-host watches requests and chat, guests know their segment and its length before going live.
3. Write the run of show: opening promise in the first minute, segments with questions, audience Q and A with a stated end, closing recap and one ask.
4. Promote honestly: a post naming the question and guests, a reminder post on the day, pinned while live. No countdown spam.
5. Plan the second life before hosting: quote posts of the best lines, a thread recap, clips if recording is available and guests agreed. Score the title and promo posts with the linter.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Space title and description, scored
- Run of show with timings and questions
- Guest brief: segment, length, rules for speakers
- Promotion posts and the follow-up plan

## Example

'Do replies beat posting? Two consultants, one pipeline each.' Host opens with the question, guests argue opposite sides with their numbers, audience Q and A, recap thread next morning with the three lines worth quoting.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A title that names a topic but no question or guests
- No moderator, so speaker requests run the room
- Running long because nobody owns the clock
- No follow-up, so the audio dies with the room

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py                           run-of-show pacing
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
