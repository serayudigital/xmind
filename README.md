<p align="center">
  <img src="assets/xmind.png" alt="XMind - X intelligence &amp; agent skills" width="100%">
</p>

# XMind

**X intelligence & agent skills.**

An X content toolkit that scores what it produces. Not a
generator that hands you a post - a set of skills that hand you a
draft, the scores that say where it is weak, and the one thing to
fix next. Built for the timeline: first lines that survive being
quoted alone, threads people finish, and replies that build a
reputation in the niche.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who you are, who you talk
to, what you sell, what you may not claim, and what your good
posts looked like.

Every skill reads them. The result is that no skill ever asks
"who is this account for?" twice, and that a post, a reply, and
an offer sound like the same person. Identity also records
whether the account has Premium, so long-form is only drafted
for accounts that can publish it.

### The Intelligence Layer

Content is scored on **7 independent dimensions** - Hook,
Content, Thread, Engagement, Discovery, Brand, Conversion - each
broken into weighted components. Thread is this platform's
retention: chains people finish, posts worth bookmarking, and
replies that keep a post alive.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what kind of first line survives a
timeline, what earns the next tap in a thread, where the
searchable words go, how a trend decays, and what a bookmark
actually means compared to a like.

### It reads your own numbers back

2 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your post metrics - views,
likes, replies, reposts, quotes, bookmarks, clicks, follows -
and answers which format earns the most worth per thousand
views, which lever your content is not pulling, and whether a
higher hook score actually paid off **for you**.
`trend_analyzer.py` ranks the trends you collected against
freshness, momentum, crowding and pillar fit, and names the one
worth joining.

Neither has a benchmark in it, because there is no published
benchmark for a good reply rate in your niche. Both compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including a standard post that runs past 280 weighted characters.

---

## Install

```bash
/plugin marketplace add serayudigital/xmind
/plugin install xmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/xmind
```

Then set up your brand memory - ten minutes, and it is the
difference between content you publish and content you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `x-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `x-post` | Single post inside 280 characters, scored |
| `x-thread` | Chain where every post earns the next tap |
| `x-longform` | Premium long-form post or Article, plus its introducing post |
| `x-quote` | Quote post: your line as headline, their post as evidence |
| `x-visual` | Photo, screenshot, chart and short-video direction, alt text included |
| `x-repurpose` | One piece rebuilt natively for the timeline, never copied raw |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `x-plan` | Content plan sized to real hours, reply windows included |
| `x-series` | Named series: promise, shape, cadence, retirement rule |
| `x-trend` | Trend judgment: type, decay, crowding, honest angle |
| `x-research` | Research from your Lists and bookmarks, ranked by outlier |
| `x-search` | X search words as plain language, never stuffed |

### Engagement

| Skill | What it does |
| --- | --- |
| `x-reply` | Replies that build reputation in the niche |
| `x-community` | Communities: rules, rituals, contribution before promotion |
| `x-space` | Spaces: title, guests, run of show, follow-up posts |
| `x-poll` | Polls whose options are the content, follow-up included |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `x-human` | The AI-fingerprint pass - rhythm, structure, stock phrases |
| `x-profile` | Profile audit against a weighted rubric, ranked repairs |
| `x-brand` | Brand identity and voice consistency in brand memory |
| `x-offer` | Offer and affiliate posts with disclosure, without promises |
| `x-audit` | Performance and profile diagnosis, ranked repairs |
| `x-analytics` | Your numbers in, one recommendation out |
| `x-experiment` | One-variable experiments judged on your own baseline |
| `x-safety` | Account safety, verification hygiene, impersonation playbook |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type post --keywords "invoice template,payment clause"

# first lines, ranked
python3 tools/hookscore.py hooks.txt

# the X checks: weighted length, hashtags, mentions, bait
python3 tools/caption_linter.py post.txt

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# thread pacing, per-post limits
python3 tools/beats.py thread.txt

# the ranked research file
python3 tools/swipe.py captured.tsv

# your own post metrics, read back
python3 tools/analytics.py posts.tsv

# the trends you collected, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "contracts,invoicing"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, an
off-limits word, or a standard post past 280 weighted characters.
That makes it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

62 tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the standard
library.

---

## What this will not do

Being straight about the edges matters more than the feature
list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing weak first lines and drafts,
  and they cannot tell you which of two good posts wins. Nothing
  that reads text can, because that is decided by your timing,
  your audience, and who X shows it to.
- **It does not fabricate.** No invented metrics, clients,
  revenue, or credentials under your name. Not even as a
  placeholder that looks plausible. If a number is needed and you
  did not supply it, the draft ships with `{{your number}}` in it
  and a flag.
- **It does not scrape X.** No scraping, no automation, no access
  to a private account. The research skills work from posts you
  collect yourself, through Lists and bookmarks.
- **It does not post.** It produces drafts and scores. You
  publish.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/xmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + x-core as the orchestrator
│   ├── x-core/                  the orchestrator
│   ├── x-post/  x-thread/  x-quote/  x-visual/
│   ├── x-reply/ x-plan/  x-human/  x-profile/
│   ├── x-community/ x-space/ x-poll/  x-repurpose/ x-audit/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               hook formulas, profile rubric, slop lexicon
│   ├── templates/               brief, hook bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       62 tests, standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
