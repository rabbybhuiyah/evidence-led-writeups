---
name: evidence-led-writeups
description: "Draft analysis articles that carry evidence a model can't."
version: 1.1.0
author: Fazly Rabby Bhuiyan (rabbybhuiyah)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [writing, articles, information-gain, linkedin, editorial, analysis, anti-ai-slop]
    category: creative
    related_skills: [humanizer, grounded-citations, ai-search-visibility, seo-technical-audit]
---

# Evidence-led writeups

A writeup earns its place by containing something a competent model could not
produce from general knowledge: your measurement, your survey, your timings,
the thing that broke. Structure and voice exist to make that thing visible.
Everything else is decoration, and decoration is what gets filtered.

Google states the same standard in its own words. Its people-first guidance asks
whether the content provides "original information, reporting, research, or
analysis", and whether it offers "insightful analysis or interesting information
that is beyond the obvious". Its AI-content guidance is blunt about the other
half: Google rewards "high-quality content, however it is produced" and treats
automation used "with the primary purpose of manipulating ranking" as a spam
violation. Style is not the variable. Meaning is.

## When to use / not

| Task | Skill |
|---|---|
| Drafting an analysis, teardown, post-mortem or comparison article | **this one** |
| Editing prose that already exists so it stops sounding machine-written | `humanizer` |
| Building a citation ledger and verified Sources block | `grounded-citations` |
| Auditing a live site's SEO | `seo-technical-audit` |
| Understanding why AI answers cite one page over another | `ai-search-visibility` |

## Step 1 — Find the sentence only you can write

Write it before anything else: **"We ran ___ on ___ and found ___."** If it
doesn't fill in, there is no article yet. Go get the data instead of writing
the piece.

Sources of information gain, strongest first:

1. Your own measurement: an export, a benchmark, timings, error logs, a diff.
2. Your own primary research: a survey of your users, interviews you ran.
3. Access: you shipped it, paid the invoice, were in the room.
4. Failure detail: what broke, what you did wrong first, what it cost.
5. A disagreement with consensus, argued from 1 to 4.

One is enough. Zero means the piece will be made of the same ingredients as
every other page on the subject, and will read that way.

## Step 2 — Measure so the claim survives scrutiny

A number without a comparison is an anecdote with a decimal point. Before you
claim an effect, decide four things and write them down:

- **Cohort.** Which pages, matched how? A URL pattern is the usual route:
  Search Console's Pages filter takes a substring or a regex, so `/best-` or
  `alternatives|vs-` defines the set. Exclude the pages you also changed.
- **Control.** A group that was not treated: same site, same period, similar
  traffic shape, no intervention. Without it, a rise in August can be seasonality
  and a fall in November can be a public holiday.
- **Window.** Same length before and after, and start the after-window at the
  date the change actually landed, not the date you noticed.
- **Metric.** Clicks, impressions, position, or conversions? Pick one primary
  metric before looking, or you will pick the flattering one afterwards.

Search Console supports the mechanics: the Performance report compares two date
ranges, two devices, two countries, or two search types side by side, and filters
accepts "items containing" or regex. That is enough to build a cohort and a
control without any analytics tool.

Report the comparison, not the level. "Comparison pages lost 38% of clicks while
the rest of the site lost 4%" is a finding. "Comparison pages lost 38%" might be
an autumn.

## Step 3 — If you have no data, make some

Most teams are one afternoon of work away from a proprietary dataset. Pick the
cheapest one that answers the question:

- **Timings.** Do the same task on each product, three times, and record seconds.
  Machine-checkable, impossible to retrieve, and nobody else will bother.
- **A small survey.** Five questions maximum, all about behaviour that already
  happened ("which did you buy last", "what broke first"), never about opinion of
  your brand. Recruit 20 to 50 users; that is enough to publish a count, not a
  percentage with two decimals.
- **An audit.** Walk the same 20 competitor pages and record what is on them:
  pricing shown, review count, refund window. Tally it.
- **Your own logs.** Error rates, support tickets, refunds, abandoned checkouts.

Then report the sample honestly. With n=24, write "14 of the 24 people we asked"
and not "58% of users", and say who they were (customers, a community, a
conference floor). A small sample described precisely is credible; a large claim
on a small sample is the thing reviewers attack first.

## Step 4 — Label every number by provenance

Three kinds, and they must not look alike on the page:

- **Measured:** "61 of the 84 accounts dropped within 48 hours."
- **Attributed:** "Gotch's study found independent roundups appeared in about
  15% more AI answers."
- **Judgement:** "By the end of the audit I was as close to certain as I get,
  99.9%, that X. That figure is my own read of the accounts, not a statistical
  result."

Never convert a judgement into a confidence interval, a p-value, or
"statistically established". A reader who asks what test produced it will get
nothing, and the one sentence they remember will be the inflated one. Stating the
limit in the same breath is harder to argue with than precision nobody can audit.

Borrowed numbers travel with their conditions. Sample, period, population and
metric are part of the number; drop them and it is a different claim wearing the
same digits. Google's guidance is explicit on the adjacent risk: if the piece
draws on other sources, it should provide "substantial additional value and
originality" rather than "simply copying or rewriting those sources". Cite the
study, keep its condition, then add what your data says about it.

If a number is only true under a condition, put the condition in the sentence:
same metric, same period, same plan, same file.

## Step 5 — Shape it in five blocks

1. **The finding**, in the first four paragraphs: what you looked at, what you
   saw, what surprised you, the mechanism in one line. A reader who stops after
   paragraph four should still have the point.
2. **What it displaced**: the common practice you are arguing against, in prose.
   Tables don't survive social platforms and they argue worse than sentences.
3. **The mechanism**: why the filter exists. This stops the advice from being a
   list of rules the reader must take on faith.
4. **What survives**: the structure that works, three to five parts, each
   illustrated with a number rather than an adjective.
5. **The gate**: a short checklist the reader can run before publishing.

Name the author near the top (Google's "Who" question). A byline with a line of
background is part of the evidence: it tells the reader who did the work.

Close on consequence: "If someone with a survey and a stopwatch can do more than
you, they will outrank you and the answer will quote them instead." Not
encouragement, not a summary of what you just said.

## Step 6 — Two passes, then the linter

**Pass 1, draft.** Get the evidence in. Don't polish while drafting; polishing
early hides the structural problem.

**Pass 2, audit.** Five questions, in this order:

1. How many paragraphs end on a short quotable line? In a 1,200-word piece, two
   is plenty. Six is a machine that believes every paragraph needs a punch.
2. How many "not X. Y." reversals? One is rhetoric; two is a tic.
3. Subjectless fragments used for drama ("Four sections carry the page.")? Once
   is fine. Three reads like a poster.
4. Does every paragraph run three or four sentences with the same
   claim-then-verdict shape? Open one up: let it wander, admit something you
   dislike about the work.
5. Would a hostile reader call the numbers decoration? Fix provenance before
   fixing style.

Then run the linter, which checks the same things mechanically:

```bash
python3 scripts/writeup_lint.py draft.txt --platform linkedin
```

It scores 0 to 10 and names what it found: punch endings against a budget of one
per four paragraphs, stacked reversals, numbers with no visible provenance,
markdown that will paste literally, AI vocabulary, signposting, and whether the
draft contains a first person, a proprietary-data cue and a concession at all.

| Score | Meaning |
|---|---|
| 0 to 5.9 | Do not publish. There is no evidence in it yet. |
| 6 to 7.9 | Structurally fine, evidence thin. One more data pass. |
| 8 to 10 | Ship after a human read. The linter cannot check whether your numbers are true. |

Finish with `humanizer`'s pattern list as a prose sweep.

## Step 7 — Voice moves that carry the weight

- Name the surprise in first person: "What surprised me was the writing in both
  groups."
- Concede: where a competitor wins, where your method was weak, what you got
  wrong first.
- Let one paragraph run long and messy, ideally the part you dislike doing.
- Concrete over abstract: "exported the same file in 40 seconds against 3
  minutes 10", not "significantly faster".
- Plain sentence-case headings, no numbers in front of them, no "Introduction".
- Active voice. "is" and "has" instead of "serves as" and "boasts".
- No em dashes, no bold lead-ins on bullets, no emoji headings.
- Vary sentence length on purpose. One very short sentence after a long one.

## Step 8 — Platform shapes

| Platform | Shape |
|---|---|
| LinkedIn article | Plain text: no `#`, no `**`, no tables. Around 1,000 to 1,300 words. Headings as plain lines. Articles allow roughly 125,000 characters and a 100-character title; a post allows 3,000 characters, and only about 140 show on a phone before "see more" (about 210 on desktop). Cover image 1920x1080. Publish with a companion feed post; an article alone reaches almost nobody. |
| X / Threads | One finding per post, numbers only, link at the end. |
| Own blog / news | Same body, plus a Sources block (`grounded-citations`) and an updated date. |

Ask which platform before formatting. The same words need a different paste.
Run the linter with `--platform linkedin` or `--platform x` to catch markdown
that would ship as literal asterisks.

## Step 9 — Before it ships

1. The proprietary sentence exists and appears in the first screen.
2. Every number is measured, attributed, or labelled as judgement.
3. A control or comparison sits behind any causal claim.
4. At least one concession or limitation is stated plainly.
5. No invented client, anecdote, or result anywhere in the draft.
6. Quotable lines number no more than one per four paragraphs.
7. There is a distribution plan. A page on your own domain proves little on its
   own; see `ai-search-visibility` on the 25/75 split.

## Pitfalls

- **Inventing a case to open with.** "A client lost 62% in nine days" is a
  fabrication unless it happened. Write the real pattern ("the pattern was
  consistent across accounts") or nothing.
- **A number with no control.** The core update was not the only thing that
  happened that month. Seasonality, a tracking change or a competitor's launch
  will all look like an algorithm if you only compare before to after.
- **Trusting an AI detector as proof.** Detectors flag AI-polished human writing:
  a study of 12 detectors found false positives on text that people wrote and
  then lightly edited with a model, and an independent evaluation of Pangram,
  OriginalityAI, GPTZero and RoBERTa notes that vendor accuracy claims are hard
  to verify because they use private data and a single threshold. Detector output
  is a signal about style, not evidence about who did the work. Never build an
  argument on it.
- **Quoting a study's number while dropping its condition.** Sample, period and
  metric travel with the number or it is not the same number.
- **Turning the finding into a seven-step listicle.** The reasoning is the value;
  a list of steps is what everyone else already published.
- **Blaming style.** "It was AI-written" is usually the wrong diagnosis: pages
  written by hand fail the same test when they carry no information gain.
- **One quotable line per paragraph.** Reads as ad copy, and it is the strongest
  tell in a second draft.
- **Shipping markdown to a social platform.** `#` and `**` paste literally.
- **Precision as a substitute for evidence.** 99.9% of nothing is nothing.

## Files

- `references/exemplar-comparison-pages.md` — a published article built with this
  method, with notes on why each move is there.
- `references/research-notes.md` — the sources behind the rules, and what each one
  settles.
- `templates/article-outline.md` — the five-block skeleton with fill-in prompts.
- `scripts/writeup_lint.py` — the scorer described in Step 6.

Published at `github.com/rabbybhuiyah/evidence-led-writeups`; keep the two in
step when editing, and re-export with LF line endings.

## Verification

Run the linter, then read it aloud. If two consecutive paragraphs have the same
shape, rewrite one. If any sentence could be pasted into a competitor's article
unchanged, it is not doing work yet.
