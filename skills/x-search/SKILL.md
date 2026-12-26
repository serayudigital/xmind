---
name: x-search
description: Make posts and profile findable in X search with plain language: the words readers type, placed in first lines, bio and alt text, without keyword stuffing. Use when the user wants to be found for a topic or asks about hashtags and discoverability.
---

# x-search

Search on X matches words people type. This skill puts those words where readers and search both see them - first lines, bio, display name, alt text - as natural sentences, and refuses the stuffing that makes an account look desperate.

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

- The topics the account wants to be found for
- Audience keywords from audience.md
- Current bio, display name and pinned post
- Posts that should have been found and were not, if known

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List the phrases a reader types, in their words, from audience.md. Tools, roles and problems beat abstract nouns.
2. Place one phrase per post in the first line as a sentence a human enjoys. If it reads like a tag list, rewrite it.
3. Audit the profile surfaces: display name, bio and pinned post carry the niche words a stranger searches before following.
4. Decide hashtags by evidence: only tags readers browse or a series owns, at most one or two. Everything else is plain language.
5. Score discovery with tools/content_scorer.py --keywords and fix the weakest component. Never claim a ranking effect nobody can verify.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Search phrases mapped to pillars
- Rewritten first lines carrying them naturally
- Bio and display name audit with fixes
- Hashtag decision with reasons

## Example

For 'invoice template' searches: first line 'Most invoice templates bury the one line clients read.' Bio names the role and the template. No hashtag, because nobody browses one for this topic.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Keyword stuffing a post until it reads as spam
- Hashtag walls borrowed from another platform's habits
- Claiming search or ranking effects that cannot be verified
- Optimizing for phrases the audience never types

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
intelligence/seo/seo-rules.json          where the searchable words go
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
