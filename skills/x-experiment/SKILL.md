---
name: x-experiment
description: Design one-variable X experiments judged on the account's own baseline: hypothesis, what changes, what stays fixed, sample size, and the decision rule written before posting. Use when the user wants to test formats, first lines, timing, or asks.
---

# x-experiment

Most X 'tests' change five things and credit the algorithm. This skill designs the honest version: one variable, a baseline from the user's own rows, enough posts to mean something, and a decision rule written before the first post ships.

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

- The question: format, first line shape, ask, timing, media
- Baseline numbers from analytics or best-content.md
- How many posts the user will honestly run
- What decision each outcome triggers

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the hypothesis as a falsifiable sentence with the metric that decides it: replies per thousand views, bookmarks, profile clicks.
2. Change one variable. Same pillar, same job, same ask, unless the ask is the variable.
3. Set the sample before starting and respect it. Two posts is an anecdote with a spreadsheet.
4. Write the decision rule now: what result adopts the change, what result kills it, what result means run it longer.
5. Record every post in the experiment table, including the embarrassing ones, and read it with tools/analytics.py at the end.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Hypothesis and deciding metric
- Experiment design: variable, controls, sample
- Decision rule written in advance
- Recording table ready to fill

## Example

Hypothesis: ending teaching posts with a specific question earns more replies per thousand views than ending with a summary. Ten posts each way, same pillar, decision rule: adopt questions if replies per thousand views rise by a third or more.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Changing format, topic and ask in the same test
- Declaring a winner from two posts
- Moving the decision rule after seeing results
- Crediting or blaming distribution with no evidence

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       experiment rows, read back
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines, ranked
tools/caption_linter.py                  the 280-character checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
