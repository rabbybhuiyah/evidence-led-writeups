# Sources behind these rules

Fetched and read while writing version 1.1.0. Each entry says what it settles so
the rule can be checked rather than trusted.

## Google's own standard

- **Creating helpful, reliable, people-first content** — Search Central docs,
  `developers.google.com/search/docs/fundamentals/creating-helpful-content`
  Settles Step 1 and Step 4. Self-assessment asks whether content provides
  "original information, reporting, research, or analysis", "insightful analysis
  or interesting information that is beyond the obvious", and, when drawing on
  other sources, whether it avoids "simply copying or rewriting those sources" and
  instead provides "substantial additional value and originality". Also the
  source of the "Who, How and Why" framing: the Who asks whether a byline exists
  and whether it leads to background about the author.

- **Google Search's guidance about AI-generated content** — Search Central blog,
  Feb 2023, `developers.google.com/search/blog/2023/02/google-search-and-ai-content`
  Settles the central claim and the biggest pitfall. Google rewards
  "high-quality content, however it is produced", and using automation "to
  generate content with the primary purpose of manipulating ranking in search
  results" is a violation of its spam policies. So the failure mode being
  described in an evidence-led critique is purpose and quality, not the presence
  of a model.

## Measurement

- **Performance report: advanced filtering and comparison** — Search Console Help,
  `support.google.com/webmasters/answer/17011165`
  Settles Step 2's mechanics: side-by-side comparison of two date ranges, devices,
  countries or search types, plus "items containing" and regex filters on queries
  and pages. That is how a cohort and a control get built without another tool.

- **Google's Information Gain patent** — Search Engine Journal,
  `searchenginejournal.com/googles-information-gain-patent-for-ranking-web-pages/524464/`
  Industry reading, not a Google statement: the patent describes assigning an
  information-gain score to rank a further set of pages relevant to a predicted
  next information need. Useful as background for why "new information" is a
  ranking concept at all; do not present it as confirmed ranking behaviour.

## Detectors

- **APT-Eval: how 12 detectors handle AI-polished text** — arXiv 2502.15666
  Settles the detector pitfall. The dataset is built from human writing that was
  then polished by models at varying intensity; detectors show false positives on
  text a person wrote, which is why detector output cannot be treated as proof of
  authorship.

- **Pangram technical report** — arXiv 2402.14873. Vendor paper claiming
  state-of-the-art accuracy. Read as a claim by the vendor, not as independent
  validation.

- **Artificial Writing and Automated Detection** — BFI working paper 2025-116,
  University of Chicago. Evaluates Pangram, OriginalityAI, GPTZero and RoBERTa on
  false positive and false negative rates, and notes that published accuracy
  claims are hard to verify: private data, a single threshold, and no accounting
  for the cost of the two error types.

## Platforms

- LinkedIn limits are reported consistently across tooling vendors rather than
  published as one canonical page: article body around 125,000 characters, title
  capped at 100, post 3,000, about 140 characters visible on mobile before "see
  more" (about 210 on desktop), article cover 1920x1080. Check the composer
  before a long paste; the numbers move.
- The paste behaviour (markdown not rendering, tables collapsing) is from direct
  testing in this skill's own use, not from documentation.
