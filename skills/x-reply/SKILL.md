---
name: x-reply
description: Write replies that build reputation in the niche: the missing fact, the fair concession, or the worked example, in your voice, under other people's posts. Use when the user wants to answer comments, join a conversation, or grow through replies instead of volume.
---

# x-reply

On X the reply is often the first impression: read by a stranger audience, judged as your work, and one tap from your profile. This skill writes replies that add evidence or the missing case, and refuses the filler and dunks that make an account look small.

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

- The post being replied to, pasted by the user
- What the user actually knows about the topic
- The relationship and size difference between accounts
- The goal: help, correct, connect, or be discovered

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the post and the replies already there. If the point is made, add the case nobody mentioned or do not reply.
2. Lead with the contribution: the missing fact, the fair concession, the number from your own work. No 'great post' throat-clearing.
3. Keep it inside one post unless the evidence genuinely needs a chain. A reply that hijacks the thread with a pitch burns the host's audience.
4. Write in voice.md register. Replies are where voice drift shows first, especially when arguing.
5. Lint and score the reply, then decide the follow-up: if the author answers, the second reply is drafted now, not improvised angry later.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The reply, ready to paste, with character count
- What it adds that the thread did not have
- The drafted follow-up if the author engages
- Accounts or threads worth a reply window this week

## Example

Under a post praising daily posting: 'Daily posting grew my reach and shrank my pipeline. The clients came from replies under buyers' posts. Volume and trust are different strategies.'

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- 'Great post' filler that says nothing about the account
- Dunking on smaller accounts for the home crowd
- Pitching under somebody else's post
- Arguing past the point where evidence stops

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
