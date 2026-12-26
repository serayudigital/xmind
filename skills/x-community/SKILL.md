---
name: x-community
description: Work an X Community well: read the room's rules and rituals, post for members first, moderate or contribute without spamming, and decide when a Community beats the timeline. Use when the user joins, runs, or wants to grow inside a Community.
---

# x-community

A Community is a room with regulars, rules and moderators, not a hashtag with members. This skill treats it that way: learn the norms before posting, contribute before promoting, and measure success by members who recognize the handle.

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

- The Community name, topic, rules and moderators
- Whether the user is a member, moderator or founder
- What the user wants: learn, be known, recruit, or sell
- Posts that did well or badly in the room, if known

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the rules and the last week of posts before writing anything. Note what gets welcomed, what gets removed, and who the regulars are.
2. Enter as a contributor: answer questions, add evidence to members' threads, welcome newcomers if that is the ritual. Promotion before contribution reads as spam in a room.
3. Adapt posts for the room: members share context the timeline lacks, so skip the basics and go to the specific. A timeline post pasted unchanged is visible.
4. If moderating, write the norms down: what is removed, how warnings work, how self-promotion is rationed. Unwritten rules become arguments.
5. Review monthly from the user's own numbers: replies from members, profile clicks, follows attributed honestly. Leave rooms that cost more than they return.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Room read: rules, rituals, regulars, promotion norms
- First three contributions drafted
- Community-adapted version of a timeline post
- Moderation norms, if the user runs the room

## Example

In a freelancers' Community, the first contribution answers a contract question with the exact clause, no link. The second shares a template members asked for. Only the third mentions the user's own offer, inside the room's promotion rule.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Pasting timeline posts into a room unchanged
- Promoting before contributing
- Treating moderators as distribution instead of hosts
- Running a Community with unwritten rules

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
