# evidence-led-writeups

An agent skill for writing analysis pieces that contain something a model could not produce: your measurement, your survey, your timings, the thing that broke. Includes a linter that scores a draft 0 to 10 on whether the evidence is actually in it.

Written for teardowns, post-mortems, comparison articles and founder essays, the kind where a reader or a retrieval system decides in ten seconds whether the page knows something it doesn't.

## The one rule

> **"We ran ___ on ___ and found ___."**

If that sentence doesn't fill in, there is no article yet. Go get the data instead of writing the piece. Google's own people-first guidance asks the same question in its own words: does the content provide "original information, reporting, research, or analysis", and is it "beyond the obvious"? Its AI-content guidance adds the other half, that Google rewards "high-quality content, however it is produced".

So style is not the variable. Meaning is. This skill is about producing the meaning and then not hiding it under prose.

## Quick start

```bash
# install as a Hermes skill
git clone https://github.com/rabbybhuiyah/evidence-led-writeups.git \
  ~/.hermes/skills/creative/evidence-led-writeups

# score a draft
python3 scripts/writeup_lint.py draft.txt --platform linkedin
```

Real output, on two drafts. First, a published article built with this method:

```
score 10.0/10  (1240 words, 31 paragraphs, 5 headings)
  punch endings 2, reversals 0, bare numbers 0, first person 5
  proprietary cues: ['we ran', 'we pulled', 'the audit', 'export']
  concession cues: ['competitor beats', 'unpleasant', 'concede']

no flags
```

Then a generic marketing draft:

```
score 2.0/10  (150 words, 8 paragraphs, 3 headings)
 - length 150 words, outside 900-1400 for linkedin
 - 4 paragraphs end on a short punch line (budget 2); cut some to clauses
 - 4 'not X, Y' reversals; one is rhetoric, more is a tic
 - markdown will paste literally: headings use #
 - AI vocabulary: underscores(1), pivotal(1), tapestry(1), foster(1), crucial(1), additionally(1)
 - signposting: let's dive, here's what you need to know
 - no first person; nothing in it sounds like a person who was there
 - no proprietary-data cue (we ran / our survey / timings / the audit)
 - no concession cue; analyses without a limit read like marketing
```

Exit code is 1 when the score is under 6, or when the platform is `linkedin`/`x` and the draft contains markdown that would paste as literal asterisks.

| Score | Meaning |
|---|---|
| 0 to 5.9 | Do not publish. There is no evidence in it yet. |
| 6 to 7.9 | Structurally fine, evidence thin. One more data pass. |
| 8 to 10 | Ship after a human read. The linter cannot check whether your numbers are true. |

## What the linter checks

- Punch endings: paragraphs that close on a short quotable line, against a budget of one per four paragraphs
- Stacked "not X. Y." reversals
- Numbers with no visible provenance in the paragraph
- Whether a proprietary-data cue exists at all (`we ran`, `our survey`, `timings`, `the audit`)
- Whether a concession cue exists
- First person, and the absence of it
- Markdown that will not survive a paste to LinkedIn or X (`#`, `**`, tables, bold lead-ins)
- AI vocabulary and signposting, em dashes, numbered headings

It judges structure and provenance, not truth. A green score means the draft is shaped like evidence; you still have to check the numbers.

## What's inside

| File | Purpose |
|---|---|
| `SKILL.md` | The method: nine steps, from "find the sentence only you can write" through measurement, provenance, structure, voice, platform shapes and the publish gate |
| `scripts/writeup_lint.py` | The scorer above. Stdlib only |
| `references/exemplar-comparison-pages.md` | A published LinkedIn article built with the method, with notes naming the move behind each block |
| `references/research-notes.md` | Every source behind the rules and what each one settles |
| `templates/article-outline.md` | The five-block skeleton with fill-in prompts |

## What makes it different

Most writing advice stops at voice, and voice is the easy half. Two rules here are the ones that are actually hard to follow:

**Numbers carry provenance.** Measured, attributed, or labelled as your own judgement. A judgement never gets dressed as a confidence interval:

> By the end of the audit I was as close to certain as I get, 99.9%, that low-effort comparison pages were a primary target of the update. That figure is my own read of the accounts, not a statistical result.

**Claims carry a control.** A before-and-after comparison is not a finding, because a fall in November might be an autumn. Search Console can compare two date ranges, two devices, two countries and two search types, and its Pages filter takes regex, so a cohort and a control are an afternoon's work.

The skill also refuses a popular shortcut: blaming AI detectors. Research on twelve of them found false positives on human text that had merely been polished by a model, and an independent evaluation notes that vendor accuracy claims use private data and a single threshold. Detector output is a signal about style, not evidence about who did the work.

## Grounded in

- Google, [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) — the self-assessment questions this skill turns into a procedure
- Google, [Search's guidance about AI-generated content](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content) — "however it is produced"
- Search Console Help, [Performance report: advanced filtering and comparison](https://support.google.com/webmasters/answer/17011165) — how to build cohorts
- APT-Eval, [arXiv 2502.15666](https://arxiv.org/html/2502.15666) and the [BFI working paper 2025-116](https://bfi.uchicago.edu/wp-content/uploads/2025/09/BFI_WP_2025-116.pdf) — on detector reliability
- Search Engine Journal on [Google's information-gain patent](https://www.searchenginejournal.com/googles-information-gain-patent-for-ranking-web-pages/524464/) — industry reading, not a Google statement

## Related skills

`humanizer` (prose sweep after the draft), `grounded-citations` (citation ledger), `ai-search-visibility` (why citation works the way it does), `seo-technical-audit` (site-level fixes).

## License

MIT. See [LICENSE](LICENSE).

Built by **Fazly Rabby Bhuiyan** ([@rabbybhuiyah](https://github.com/rabbybhuiyah)).
