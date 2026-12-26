---
name: x-poll
description: Write X polls whose options are the content: a real question, options that reveal how the niche thinks, and the follow-up post that interprets the result honestly. Use when the user wants audience signal, a conversation starter, or data for a thread.
---

# x-poll

A poll is a question the account genuinely wants answered, with options interesting enough that voting feels like taking a position. This skill writes the question, the options, and the follow-up that reports the result without pretending a self-selected vote is research.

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

- The decision or curiosity behind the poll
- What the user will do with each possible result
- The audience segment whose answer matters
- How long the poll should run, and why

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State what each result would change. If nothing changes, it is bait wearing a poll costume; write a post instead.
2. Write options that are real positions, mutually exclusive, in the audience's words. Joke options win votes and teach nothing.
3. Frame the post above the poll with context and the user's own stake, inside 280 characters. The question must survive being quoted.
4. Plan the follow-up before posting: report the result, name the sample honestly, and say what it changed. The follow-up is where trust is built.
5. Lint and score the framing post. Never promise the poll decides something it does not.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Poll question and options, ready to paste
- Framing post with character count
- Follow-up post drafted for the likely results
- What each result would change, stated

## Example

'Where do your clients actually come from?' Options: my posts, my replies, referrals, other. Framing post admits the author's answer came from replies. Follow-up reports the split and the caveat that voters are the author's audience, not the market.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Polls whose result changes nothing
- Joke options that hijack the signal
- Reporting a self-selected vote as market research
- No follow-up, so voters never learn the result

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
