---
name: x-thread
description: Write an X thread where every post earns the next tap: a first post that names the whole payoff, escalating posts with a proof post and a turn, and a final post that delivers and asks once. Use when an idea needs more than 280 characters but should stay native to the timeline.
---

# x-thread

A thread is a chain of posts that are also read alone, out of order, in strangers' timelines. This skill builds chains that survive that: the first post promises the whole payoff, every following post adds a fact or a turn, and the final post closes every loop the first one opened.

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

- The payoff: what the reader can do or decide at the end
- The material: your numbers, screenshots, steps, or story beats
- The job: teaching, proof, authority, or sales - pick one
- How many posts the material honestly needs, if known

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the final post first. If the payoff cannot be stated in 280 characters, the thread is not ready to draft.
2. Write the first post as the whole promise plus the reason to keep tapping. No 'a thread', no throat-clearing, no numbered list of what is coming instead of the thing itself.
3. Draft the middle as escalation: setup, the turn where the obvious answer fails, the proof post with your evidence, then the mechanism. Run tools/beats.py to check each post fits the limit and none is only a transition.
4. Make every post fair alone. A reader who meets post four in a timeline should get a complete thought and a reason to open the chain.
5. Score the chain with tools/content_scorer.py --type thread, lint the first and final posts, and fix the weakest component before adding a single post.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The first post, scored, with the payoff named
- The full chain, post by post, each inside the limit with counts
- The proof post and the turn, identified
- The final post: payoff restated, one ask, no new claims

## Example

First post: 'I read 40 invoice templates so you do not have to. Clients read exactly one line, and it is not the total.' Then the clause, the turn (the total is read last, if at all), a proof post with the user's own template, and a final post with the one-line fix and a bookmark ask.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A first post that announces a thread instead of promising a payoff
- Middle posts that repeat the previous post in new words
- Loops opened for suspense and never closed
- A final post that introduces a new claim or a second ask

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py                           thread pacing and per-post limits
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
