# Exemplar: "What the November 2026 core update did to comparison pages"

A LinkedIn article written with this skill. The notes after the text name the
move behind each block so the structure can be reused on a different subject
rather than copied.

---

What the November 2026 core update did to comparison pages

We pulled Search Console data for SaaS, e-commerce and local accounts after the
November 2026 core update and looked only at pages targeting "best X", "X
alternatives" and "X vs Y". By the end of the audit I was as close to certain as
I get, 99.9%, that low-effort comparison pages were a primary target of the
update. That figure is my own read of the accounts, not a statistical result.

Two failure shapes showed up. Some fell off a cliff inside 48 hours. Others bled
for weeks, a few percent at a time, until they were gone from the first two
pages. What surprised me was the writing in both groups. Clean grammar, clean
spelling, every competitor named, every relevant term in place. We ran the
affected URLs through AI detection, Pangram with GPTZero as a second opinion,
and they came back 100% machine-written.

Machine writing was not the cause. Half the web reads like that now and plenty
of it ranks. Those pages were thin in a different way: nothing on them required
anyone to have done the work.

The playbook is easy to picture. Ask a chatbot for publicly available facts
about six competitors, assemble a listicle, put your own logo at number one,
publish. The result answers "what are the alternatives" without having touched
an alternative, and it reads like a table with adjectives.

What separated the survivors

The pages that held their positions came from first-hand use rather than from
summaries of what was already published. They carried data that did not exist
anywhere else: test results, timings, prices actually paid, survey answers from
real users. They said out loud that the publisher had a horse in the race, then
named the places where a competitor was better.

Almost every page that fell was relevant. Relevance is what got it into the
comparison in the first place; what removed it was the absence of anything you
could only learn by doing the work.

AI answers apply a second filter, and it is stricter than Google

Rankings and AI visibility are not separate games. AI answers are built on
retrieval, so a page that loses search visibility rarely appears in an answer
either. The extra step is the one that catches self-promotion even when a page
still ranks.

NLP resolves entities. A model reading "Best AEO Tools for Agencies" knows the
domain publishing it is the same entity as the tool at number one. That
conflict is obvious to a machine in a way it is not to a human skimming a
comparison table.

Nathan Gotch's research measured what happens next. Across a set of citations,
including pages that were themselves among the top three cited sources, when a
page ranked its own brand first and was the only source mentioning that brand,
the AI Overview dropped the brand and recommended only the competitors named
beside it. Brands that appeared in independent roundups showed up in about 15%
more AI answers.

The standalone models do the same thing in public. Over the four to six months
before that study, Claude and DeepSeek added disclaimers thousands of times when
passing on a self-promoted recommendation, telling the reader the advice came
from the brand's own site.

Writing a comparison as if you were a neutral third party never fooled anyone,
and now the models say so in the answer.

The structure that survives

Four sections carry the page.

Open with who it is for and what your interest is, above the fold, not in a
footnote. One line that says this is written by the company selling one of
these tools. The rest of the page then reads as a comparison rather than a
pitch.

Show the work. Sign up for the competing products and use them on a real task.
Publish the method: what you did, on which plan, on what day, and what broke.
Add one piece of data a model cannot synthesize, such as a survey of your own
users or timings you recorded. In practice that section does more for the page
than the other three combined.

Back up the wins. "The fastest option" is a claim. "Exported the same file in 40
seconds against 3 minutes 10" is evidence, and evidence is what gets quoted.

Concede the losses. Name the area where a competitor beats you and explain why.
This is the part I find genuinely unpleasant to write, because it hands
ammunition to people who would rather you didn't, and every instinct says to
soften it or move it below the fold. It is also the only section a reader
cannot get from your feature list, which is why it is the section that makes the
whole page believable. A comparison with no concessions is a pricing page with
extra steps.

How to use AI without writing the same page as everyone else

None of this means dropping AI from the workflow. It means changing the job you
give it.

Prompt a model for "best baseball cleats" and it returns Nike at number one,
drawn from training data and whatever it retrieves. You have paid for the
internet's consensus, which anyone typing the same prompt already has.

Turn it around. Survey the players first: what they wear, what wore out, what
gave them blisters in the fourth inning. Hand that dataset to the model and ask
it to find the patterns and structure the comparison. The analysis runs faster
than any human team, but the input is yours, and that input is the part a
competitor cannot copy.

The 25/75 problem

An excellent page on your own domain is weak proof of anything. In the AI
recommendation equation, what you publish accounts for roughly a quarter of the
outcome. The other three quarters happen off your site: mentions elsewhere,
links, what customers say in reviews, whether people with no reason to like you
still recommend you.

That is why publishing five posts a week to hit a quota is not a strategy.
Search rewards depth. Social rewards frequency, because social content dies in
a day. The two sets of advice get mixed up constantly.

Nathan Gotch's framing is the one I keep coming back to. Plan as if you release
one flagship piece a month, the way a director releases a film every few years.
The constraint forces the research, the testing and the awkward concession
section. After publishing, the work becomes promotion: pull micro-content out of
the flagship, chase links, get into independent roundups where somebody else
vouches for you.

Before you publish, check six things

You signed up for and used every product on the page, not only your own.

There is at least one thing on the page nobody else has published: survey data,
timings, prices you paid, screenshots you took.

The first screen says who wrote it and what they sell.

At least one competitor is named as better at something specific, with evidence.

The section on your advantages cites evidence instead of superlatives.

There is a plan for the off-site half: clips, outreach, pitches to independent
roundups.

The pages that went down had nothing on them that required a company to exist.
Anyone with a prompt could rebuild one in an afternoon. If someone with a survey
and a stopwatch can do more than you, they will outrank you, and the AI answer
will quote them instead.

---

## Why each move is there

- **Paragraph 1** states scope, the finding, and the provenance of the number in
  one breath. "As close to certain as I get, 99.9% ... my own read, not a
  statistical result" is the sentence that keeps the rest of the piece honest.
- **Paragraph 2** leads with the shape of the failure (cliff vs bleed) because
  two named patterns are more quotable than a percentage. "What surprised me"
  is the first-person hook; a report would write "notably".
- **Paragraph 3** kills the tempting wrong diagnosis (AI writing) and installs
  the real one (no information gain). Everything after depends on this turn.
- **Paragraph 4** gives the strawman playbook in one concrete image, ending on a
  comparison instead of a slogan ("a table with adjectives").
- **Survivors block** answers the obvious objection ("but those pages were
  relevant") out loud, which is what an honest analysis does and a promotional
  one avoids.
- **Mechanism block** earns the advice: entity resolution explains why a
  self-ranked listicle fails, so the rules later read as consequences.
- **Concession paragraph** is deliberately the longest and most personal in the
  piece. It is the paragraph a reader who has written one recognises.
- **Gate list** is plain sentences, not bolded labels, because the reader is
  meant to scan and act, not admire the formatting.
- **Close** ends on consequence for the reader, not a summary and not
  encouragement.
