#!/usr/bin/env python3
"""Score a draft against the evidence-led writeup standard.

Usage:
    python3 writeup_lint.py draft.txt                     # blog/plain
    python3 writeup_lint.py draft.txt --platform linkedin  # article paste rules
    python3 writeup_lint.py draft.txt --json

Prints a 0-10 information-gain score with the evidence behind it, then flags:
numbers with no provenance cue, quotable-line density (punch endings), stacked
"not X. Y." reversals, markdown that will paste literally on a social platform,
bold lead-in bullets, AI vocabulary, signposting, missing first person, missing
concession, missing proprietary-data marker, and missing byline/framing.

Exit 1 when the score is under 6, or when --platform linkedin|x finds markdown
that survives the paste badly.

Stdlib only. It judges structure and provenance, not truth: a green score means
the draft is shaped like evidence, and you still have to check the numbers.
"""
import argparse
import json
import re
import sys

AI_WORDS = [
    "delve", "underscore", "underscores", "underscoring", "pivotal", "tapestry",
    "testament", "showcase", "showcases", "showcasing", "foster", "fostering",
    "garner", "interplay", "intricate", "intricacies", "crucial", "additionally",
    "moreover", "furthermore", "leverage", "robust", "seamless", "holistic",
    "myriad", "landscape", "realm", "navigate the", "game-changer", "deep dive",
    "double down", "at the end of the day", "in today's", "it's worth noting",
    "in the ever-evolving", "unpack", "circle back", "move the needle",
]
SIGNPOSTS = [
    "let's dive", "let's explore", "let's break this down", "here's what you need to know",
    "without further ado", "in this article", "this guide will", "we will explore",
]
PROVENANCE = [
    "of the", "study", "found", "measured", "sample", "survey", "timing", "logged",
    "exported", "according to", "we looked", "we ran", "we pulled", "i counted",
    "my own read", "own read", "not a statistical", "percent", "median", "average", "out of",
]
PROPRIETARY = [
    "we ran", "we pulled", "we looked", "we measured", "our survey", "we surveyed",
    "we tested", "in our test", "our data", "i counted", "we audited", "the audit",
    "export", "benchmark", "timings", "screenshots",
]
CONCESSION = [
    "worse", "weakness", "limitation", "competitor beats", "beats us", "loses to",
    "unpleasant", "i was wrong", "we were wrong", "got wrong", "concede", "downside",
    "does not work", "fails when", "trade-off", "honest", "uncomfortable",
]


def paragraphs(text):
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    body, headings = [], []
    for idx, b in enumerate(blocks):
        # A leading line with no full stop is the piece's title, not a paragraph.
        is_title = idx == 0 and "\n" not in b and len(b.split()) <= 16 and not b.rstrip().endswith(".")
        if is_title or (len(b.split()) <= 8 and not b.endswith(".") and not re.match(r"^[-*\d]", b)):
            headings.append(b)
        else:
            body.append(b)
    return body, headings


def sentences(par):
    parts = re.split(r"(?<=[.!?])\s+", par.replace("\n", " "))
    return [p.strip() for p in parts if p.strip()]


def lint(text, platform):
    body, headings = paragraphs(text)
    words = len(text.split())
    flags, evidence = [], {}

    # --- size
    limits = {"linkedin": (900, 1400), "x": (60, 400), "blog": (400, 4000)}.get(platform, (400, 4000))
    if not limits[0] <= words <= limits[1]:
        flags.append(f"length {words} words, outside {limits[0]}-{limits[1]} for {platform}")
    evidence["words"] = words
    evidence["paragraphs"] = len(body)
    evidence["headings"] = len(headings)
    if not body:
        return 0, flags + ["no paragraphs found"], evidence

    # --- quotable-line density: single-sentence paragraphs and punch endings
    short = [p for p in body if len(sentences(p)) == 1 and len(p.split()) <= 22]
    punch = []
    for p in body:
        ss = sentences(p)
        if len(ss) >= 2 and len(ss[-1].split()) <= 9:
            punch.append(p)
    evidence["short_paras"] = len(short)
    evidence["punch_endings"] = len(punch)
    limit = max(2, len(body) // 4)
    if len(punch) > limit:
        flags.append(f"{len(punch)} paragraphs end on a short punch line (budget {limit}); cut some to clauses")

    # --- reversals: "X was not the cause. Y was." pattern candidates
    reversals = []
    flat = " ".join(body)
    for m in re.finditer(r"([^.]{0,80}\b(?:is|was|are|were)\s+not\b[^.]{0,80})\.\s+((?:It|That|This|They|None of this)\b[^.]{0,120})\.", flat):
        reversals.append((m.group(1) + ". " + m.group(2))[:120])
    evidence["reversals"] = len(reversals)
    if len(reversals) > 1:
        flags.append(f"{len(reversals)} 'not X, Y' reversals; one is rhetoric, more is a tic: " + " | ".join(reversals[:3]))

    # --- markdown that pastes badly
    md = []
    if re.search(r"(?m)^#{1,6}\s", text):
        md.append("headings use #")
    if "**" in text:
        md.append("bold ** markers")
    if re.search(r"(?m)^\s*\|", text):
        md.append("markdown table")
    if re.search(r"(?m)^\s*[-*]\s+\*\*", text):
        md.append("bold lead-in bullets")
    if platform in ("linkedin", "x") and md:
        flags.append("markdown will paste literally: " + ", ".join(md))

    # --- AI vocabulary and signposting
    low = text.lower()
    hits = {w: low.count(w) for w in AI_WORDS if re.search(r"\b" + re.escape(w) + r"\b", low)}
    if hits:
        flags.append("AI vocabulary: " + ", ".join(f"{k}({v})" for k, v in list(hits.items())[:6]))
    signs = [s for s in SIGNPOSTS if s in low]
    if signs:
        flags.append("signposting: " + ", ".join(signs))
    if "\u2014" in text:
        flags.append(f"{text.count(chr(8212))} em dashes; use commas or periods")

    # --- numbers without provenance
    bare = []
    for i, p in enumerate(body, 1):
        if not re.search(r"\d", p):
            continue
        pl = p.lower()
        if not any(c in pl for c in PROVENANCE) and not any(u in p for u in ["%", "৳", "$", "€", "ms", "min", "/"]):
            bare.append(f"p{i}: " + p[:90].replace("\n", " "))
    evidence["bare_numbers"] = len(bare)
    if bare:
        shown = "; ".join(bare[:2])
        flags.append(f"{len(bare)} paragraph(s) with a number and no visible provenance: {shown}")

    # --- voice markers
    first = len(re.findall(r"\b(I|we|my|our)\b", text))
    own = [c for c in PROPRIETARY if c in low]
    conc = [c for c in CONCESSION if c in low]
    evidence["first_person"] = first
    evidence["proprietary_cues"] = own[:4]
    evidence["concession_cues"] = conc[:4]
    if first == 0:
        flags.append("no first person; nothing in it sounds like a person who was there")
    if not own:
        flags.append("no proprietary-data cue (we ran / our survey / timings / the audit); the piece may lack information gain")
    if not conc:
        flags.append("no concession cue; analyses without a limit read like marketing")

    # --- structure
    if len(headings) == 0 and words > 500:
        flags.append("no section headings; long prose with no handles is hard to scan")
    if any(re.match(r"^\d+[.)]\s", h) for h in headings):
        flags.append("numbered headings read as a report, not a piece")

    # --- score
    score = 0.0
    score += 2.0 if own else 0.0
    score += 1.5 if not bare else max(0.0, 1.5 - 0.5 * len(bare))
    score += 1.5 if conc else 0.0
    score += 1.0 if first else 0.0
    score += 1.5 if len(punch) <= limit else 0.5
    score += 1.0 if not hits else 0.0
    score += 0.5 if not signs else 0.0
    score += 1.0 if not (platform in ("linkedin", "x") and md) else 0.0
    score = round(min(10.0, score), 1)
    return score, flags, evidence


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--platform", default="blog", choices=["blog", "linkedin", "x"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = open(a.path, encoding="utf8").read()
    score, flags, ev = lint(text, a.platform)
    if a.json:
        print(json.dumps({"score": score, "flags": flags, "evidence": ev}, indent=2))
    else:
        print(f"score {score}/10  ({ev['words']} words, {ev['paragraphs']} paragraphs, {ev['headings']} headings)")
        print(f"  punch endings {ev['punch_endings']}, reversals {ev['reversals']}, bare numbers {ev['bare_numbers']}, first person {ev['first_person']}")
        print(f"  proprietary cues: {ev['proprietary_cues'] or 'none'}")
        print(f"  concession cues: {ev['concession_cues'] or 'none'}")
        print("\nflags:" if flags else "\nno flags")
        for f in flags:
            print(" -", f)
    hard = score < 6 or (a.platform in ("linkedin", "x") and any("paste literally" in f for f in flags))
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
