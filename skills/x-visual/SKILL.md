---
name: x-visual
description: Direct photo, screenshot, chart and short-video posts for X: first frame and captions that carry meaning muted, alt text, and post copy that adds what the media cannot say. Use when the user has media to post or wants a video idea shaped for the timeline.
---

# x-visual

Media on X is judged in a muted timeline at phone size. This skill directs the visual and the words around it together: the first frame makes the promise, captions carry the meaning without sound, and the post copy adds the point instead of describing the picture.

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

- The media: photo, screenshot, chart, or video, described or supplied
- The one point the media proves or shows
- What must be cropped, blurred or left out for privacy
- Whether captions exist, and in whose words

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the point in one sentence. If the media does not prove or show that sentence, the media is decoration; say so.
2. Direct the first frame: one subject, readable at timeline size, text of six words or fewer that does not copy the post's first line.
3. For video, script the first spoken line to match the first frame's promise, burn in or attach captions, and cut anything that only works with sound on.
4. Write alt text that describes the media for a reader who cannot see it, in plain searchable words.
5. Write the post copy with x-post discipline: the point, the context the media lacks, one ask. Lint, score with --type video, and check the screenshot for private details before anything ships.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- First-frame direction and on-media text
- Caption script or caption check for video
- Alt text, ready to paste
- Post copy with character count and the one ask

## Example

Screenshot of an invoice template with the payment clause highlighted, client details cropped out. Post copy: 'Clients read one line. It is this one, and most templates bury it under the total.' Alt text names the clause and the highlight.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Post copy that narrates the image instead of adding the point
- Screenshots carrying client names, amounts or notifications
- Video that only makes sense with sound on
- On-media text repeating the first line word for word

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
