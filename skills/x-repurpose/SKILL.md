---
name: x-repurpose
description: Adapt one piece of work into native X formats - a post, a thread, a quote of your own post, a Space topic - without copying another platform's caption raw. Use when the user has an article, video, newsletter or older post to bring to X.
---

# x-repurpose

Repurposing fails when the original format's habits travel with it: the caption written for a photo, the intro written for a video. This skill extracts the idea and rebuilds it natively for the timeline, in the order the formats earn their keep.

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

- The source piece, pasted or summarized by the user
- Which formats are wanted, or permission to recommend
- What is new since the source published: results, corrections, replies
- The job on X: conversation, authority, proof, or sales

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Extract the one idea and the best evidence. Everything else in the source is supporting material, not cargo.
2. Build the anchor first: usually the thread or long-form that carries the full argument. Versions come after the anchor, never before.
3. Derive the single post from the strongest line, rewritten for 280 characters and quoted-alone fairness. It is a new post, not the first paragraph pasted.
4. Plan the second life: quote your own post with the update, reply to it with the correction, or take the argument to a Space. Name the trigger, not just the format.
5. Score each version separately. A strong thread does not excuse a weak introducing post.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The anchor piece, scored
- The single-post version with character count
- The second-life plan: quote, reply or Space, with its trigger
- What was deliberately left behind from the source, and why

## Example

A newsletter on invoice clauses becomes a thread (the clause, the turn, the template), a single post from the strongest line, and a planned quote post a week later with the first client reply it produced.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Pasting a caption or intro written for another platform
- Publishing every version the same day to the same audience
- Repurposing a claim the user no longer holds
- Counting the source's numbers as if they were X results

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
