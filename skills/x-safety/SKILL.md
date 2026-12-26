---
name: x-safety
description: Account safety and verification hygiene for X: login protection, session and app access review, impersonation and scam patterns, and what to do when something looks wrong. Use when the user worries about account security, verification, or suspicious messages and mentions.
---

# x-safety

An X account is a reputation with a login. This skill covers the hygiene that protects it - authentication, sessions, connected apps, impersonation checks - in general terms the user verifies in the app, without inventing platform policy or promising recovery outcomes.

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

- What prompted the concern: message, mention, login alert, impersonation
- Current protections the user knows are on
- Whether the account earns money or carries client trust
- Verification status from identity.md

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Secure the basics first: strong unique password, two-factor authentication on, backup codes stored offline. The user does this in the app; the skill provides the checklist, never asks for codes or passwords.
2. Review sessions and connected apps with the user reading their own settings. Anything unrecognized gets revoked by the user, then the password changes.
3. Teach the scam patterns: fake verification offers, 'support' accounts asking for codes, impersonators copying avatar and handle with one letter changed. X staff will not ask for a password or code in a DM; treat any such ask as hostile.
4. For impersonation, document before reporting: screenshots, URLs, dates. Report through the app's own flow and warn followers from the real account if clients could be targeted.
5. Write the recovery plan down: backup codes location, trusted contact, what followers are told and where. Verify every step against the app, because interfaces and policy change.

## Output

Return the XMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Security checklist with status per item
- Sessions and apps review list for the user to confirm
- Scam patterns relevant to this account, named
- Impersonation and recovery plan

## Example

A DM offers a verification badge for a fee and asks for a login code. Checklist response: do not reply, do not click, report and block, confirm two-factor is on, warn followers if the impersonator copied the avatar.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Sharing passwords or codes with anyone, including this skill
- Trusting a 'support' account that arrived by DM
- Inventing platform policy or recovery guarantees
- Skipping backup codes until the phone is lost

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape X or read a private account. Research works
  from what the user collects by hand.
- It does not predict views, replies or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/identity.md          account facts and verification
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/templates/output-receipt.md       the block to print
```
