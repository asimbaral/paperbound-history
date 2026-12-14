---
name: "viral-history-script-check"
description: "Audit a 14-beat history short script for hook strength, open loops, newcomer context, accuracy, sourcing, TTS readiness and length budget; returns a scored report with exact line fixes."
---

# Viral History Script Check

Audit short-form history scripts in the 14-beat `| # | Voiceover | On screen |` format, whether written with `viral-history-script` or by hand. The target is a script that goes viral **and** teaches truthfully. This skill finds every place a script falls short and gives a ready-to-paste fix for each one.

## Inputs

- The script file (.md), with one or more films.
- Optional: the previous version. It sets the length baseline and the message to keep.
- Mode: **report** (the default), or **report and apply fixes** if the user asks.

## Audit rules

1. **Gates first.** Accuracy, Sensitivity, Length and Structure are pass/fail. If any gate fails, the script doesn't ship, whatever it scores.
2. **Then score the craft out of 100** with the rubric below.
3. **Every issue is actionable:** the film, the beat, the exact text, why it fails, a ready-to-paste fix, and the time impact (± seconds).
4. **Surgical, not wholesale.** Fix lines. Don't rewrite the script unless the user asks.
5. **Protect what works.** List two or three strengths per film so the fixes don't remove them.
6. **Same message.** Fixes keep the hook, the story order and the meaning, unless the hook or the story itself is the problem.
7. **Read the voiceover the way a listener hears it:** top to bottom without the on-screen text first, then with it.

## Procedure

### Step 1: Run the automated audit

Save the script at the end of this skill as `script_audit.py` in the working folder and run:

```
python3 script_audit.py SCRIPT.md --baseline PREVIOUS.md
```

For a new script, leave out `--baseline`; it then checks the default 90-second target. `--film N` audits a single film.

For each film, the script reports:
- the beat count, words, syllables and pauses, and the estimated time (and how it compares with the baseline);
- for each beat: its word count, a hint about how it hands off to the next beat, digits, symbols or emoji in the voiceover, long sentences, slow beats, repeated words, and on-screen text that isn't ALL CAPS or is too long;
- the hook's length, its Gen Z markers, and any names, places or dates in it (a general hook has none); banned slang; and the number of questions;
- whether the Hook drafts section has exactly four drafts, all general, with none labelled "too specific" or "rejected";
- any "Next:" tease, "NEXT →" card or next-part line (there should be none; films end on their own payoff);
- every capitalised name at its first voiceover mention (for the newcomer audit);
- missing sections, and a Sources section without URLs.

**Limits:**
- Syllables are counted by a rule of thumb, and the time model compares versions; it doesn't predict the render.
- The name list only covers capitalised words. Check lowercase terms (smallpox, mita, inflation, immunity) by reading.
- "CHECK manually" in the hand-off column only means the script couldn't tell. It doesn't mean the hand-off failed.

### Step 2: Gate A, Structure

PASS only if each film has exactly 14 beats numbered 1–14, the table parses, and every section is present: Slug, Format, Music, version note, Newcomer check, Hook drafts (four general drafts and a Pick), Sources, Simplifications / flags, the Script table and the Loop map.

### Step 3: Gate B, Length

- **Revision:** each film is at or under the baseline in words, syllables **and** estimated speech time.
- **New script:** estimated total up to 2 s over the target (90 s by default), with a voiceover of about 200–225 words.
- **If it fails,** list trims until the film is under budget, with the seconds each one saves. Use the trimming ladder: move dates and names to the on-screen text, describe instead of naming, merge fragments, cut repeated points, shorten words, drop filler.

### Step 4: Gate C, Accuracy and sourcing

1. **Claim ledger.** List every factual claim in the voiceover **and** the on-screen text: numbers, dates, names, places, quotes, cause and effect, superlatives. Mark each SOURCED (in the Sources section), SOURCED-WEAK (one source, or Wikipedia only) or UNSOURCED.
2. **Verify the five riskiest claims** with web search, if you have it: the hook's claim; any "first", "only", "last" or "biggest"; the exact wording of every quote; any date where sources might disagree; and any figure in the on-screen text. Each needs two independent sources. If you can't search, write "not independently verified in this audit" for each.
3. **Consistency checks:** the hook's numbers match the body's; the voiceover matches the on-screen text (same figures, same hedges); each date is the same everywhere; the spelling is consistent with the series.
4. **Pitfall checks**, the real failure modes from this series:
   - **Conflation:** a quote attached to the wrong event or date.
   - **Allegiance or employer errors:** who served whom, and who fought whom.
   - **Hook contradicts body:** "in half" vs 20,000 → 6,800.
   - **Date drift between beats:** 1494 vs "two years before Naples" (1495).
   - **Range written as a point:** "by 1600" for "1600–1650".
   - **Causation that contradicts chronology:** "so" followed by an event that started earlier.
   - **Overclaimed evidence:** a treponemal skeleton isn't confirmed syphilis; a source's "likely" stated as certain.
   - **Implied intent:** calling a disease a "weapon".
   - **Unverified superlatives:** "last" vs "last major".
   - **Exact years where sources disagree:** use the decade.
   - **Quotes** that aren't verbatim, or archaic quotes with no gloss.
   - **A narrator's gloss that could be mistaken for the quote:** "Translation:" has to be its own sentence.
5. **Fail the gate** if anything UNSOURCED is in the hook, if any contradiction remains, or if a quote isn't verbatim.

### Step 5: Gate D, Sensitivity

Fail the gate if the script has any of these:
- slang or a joke about victims or suffering;
- gore or graphic description;
- sensational visuals: victim photos, atrocity or cannibal images, people in chains;
- invented names, dialogue or composite characters;
- a contested term (for example, genocide) the sources don't support;
- a living people written as if they vanished;
- a POV hook that casts the viewer as a perpetrator;
- a sensational self-reported claim stated as fact.

### Step 6: Score the hook (20)

| Criterion | Points | Scores 0 when | Scores full when |
|---|---|---|---|
| Shock / surprise | 4 | it's a generic intro ("In 1520…") | it overturns a common belief or states a jaw-dropping fact |
| Curiosity gap | 4 | it's answered straight away | it leaves a specific question open until beat 9 or later |
| Truth | 4 | it exaggerates or drops a hedge | it matches the sources and their hedges exactly (a 0 here also fails the Accuracy gate) |
| Generality | 3 | it names a person, people, place or event, gives a date, or uses jargon | it uses only everyday words anyone gets with zero background, and beat 2 sets up who, where and when |
| Gen Z voice and tone | 3 | it's stiff, or uses cringe slang | it has a natural marker or rhythm, and the tone fits the topic |
| Length | 2 | the first sentence is over 14 words or the beat is over 22 | the first sentence is 14 words or fewer and the beat is 10–18 |

**A hook that isn't general is a MAJOR issue, whatever it scores.** Fix it by swapping each specific for an everyday word (a person → "guys" or "a prisoner"; a people or empire → "an empire"; a country → "a country"; a colony → "one colony"; continents → "explorers" or "a whole new world"; a named group → "the settlers"; a date → a duration or nothing; a disease's name → "a disease"). Then move the specifics to beat 2 ("That country was Spain.").

**Every hook draft must be general too, not just the pick.** Too-specific drafts should never be written, not even as rejected options. Any draft with a name, a place, a date or jargon, any draft labelled "too specific" or "rejected", and any draft that breaks the tone rules is a MAJOR issue. Fix: replace it with a new general draft using a different formula. Don't just relabel it.

If the hook scores under 15/20 or isn't general, write three general alternatives using different formulas: disbelief + number, paradox + tag, reverse flow, "basically" reframe, absurd but true + "No, really.", their own words + "Literally.", plot twist, blame game, imagine, POV. Myth-bust and quiz hooks are fine only if the whole line stays general.

### Step 7: Score the open loops (20)

Build a **transition table** for the 13 hand-offs (1→2 through 13→14):

| Transition | What's left open at the end of beat N | Paid off at | Rating |
|---|---|---|---|
| 3→4 | "Spain was losing." (so how does Spain win?) | 4 ("But one sick man…") | ✓ |

✓ = the tension carries over · ~ = weak (a flat statement; the next beat continues but pays nothing off) · ✗ = dead (no tension, or a jump to an unrelated topic).

- **Hand-off score (14 points):** 14 × (number of ✓ + 0.5 × number of ~) ÷ 13, rounded.
- **Hook loop paid off late (3 points):** at beat 9 or later, or in the payoff.
- **Closed ending (3 points):** beat 13 closes the hook's loop (a callback or the bigger picture) and beat 14 is the payoff, with no "Next:" tease or call to watch another part.
- Log fake loops (teased, never delivered) and unpaid loops as MAJOR issues.
- For each ~ or ✗, rewrite the end of that beat or the opening of the next using a loop tool: a question · a cliffhanger "But…" · an incomplete reveal · numbered reasons · clues · escalation ("And … kept…") · "That's when…" · a one-word sting ("Almost.") · a mini-mystery.

### Step 8: Score newcomer context (20)

1. **Entity table (12 points).** List every person, people, place, institution, event and term at its first voiceover mention. Start from the script's name list, then add lowercase terms by reading.

   | Entity | Beat | Tag in the voiceover | OK? | Fix |
   |---|---|---|---|---|
   | Hernán Cortés | 2 | "Spanish conqueror … hunting for gold" | ✓ | — |

   Points = 12 × tagged entities ÷ all entities.
2. **Cold-listen test (4 points).** Read the voiceover alone as a 14-year-old with no history. Count each confusion: "who?", "where?", "what's that word?", "why does that matter?". Score 4 minus the number of confusions (minimum 0), and list each one with a fix.
3. **Archaic words and jargon defined (2 points):** dear, hath, title, Neapolitan, mita, inflation, immunity, and so on.
4. **Sound-only test (2 points):** the voiceover makes complete sense without the on-screen text. Also note the result of the **mute test**, unscored: does the on-screen text alone carry the key numbers and names?
5. **Beat 2 bridge (unscored, but required):** beat 2 ties the hook's general words to the specifics, saying who, where and when ("Those guys were Spanish soldiers led by Francisco Pizarro." / "That country was Spain."). A missing bridge is a MAJOR issue.

Flag more than 10 names in the voiceover, and suggest which ones to describe instead and move to the on-screen text.

### Step 9: Score value and clarity (15)

- What happened is clear after one listen (3).
- How or why: the mechanism is explained in plain words (4).
- Why it matters, or a modern anchor (today's Mexico City, Thanksgiving, why Brazil speaks Portuguese) (3).
- At least one number made human (a family of five, "two in three") (2).
- The payoff line is accurate, memorable, and answers the hook (3).

### Step 10: Score virality craft (15)

- **First two seconds (3):** the opening words are already the surprise, with no throat-clearing.
- **Re-hooks (3):** one around 30% of the way in (beats 4–6) and one around 60% (beats 8–10).
- **Emotional peak (2):** in beats 9–12.
- **Pacing (2):** no beat over about 28 words, varied sentence lengths, and no two context beats in a row without tension.
- **Quotable line (2):** a line people would quote or screenshot, often the payoff.
- **Honest comment trigger (1):** a myth-bust, "still argued", or a surprising modern link. Never bait built on misinformation.
- **Strong last line (2):** the film ends on its most quotable words, the line people would rewatch for, not on a tease.

### Step 11: Score production and TTS (10)

- The voiceover is TTS-ready: numbers written as words, no digits, symbols or emoji (3).
- Pronunciation risks are handled: hard names have phonetic hints in Flags, or are replaced by descriptions (1).
- The on-screen text is ALL CAPS, short and consistent with the voiceover, with the hedges kept (3).
- Spelling is consistent with the series (1).
- The visual notes follow the ethics rules: map cues, no graphic images (2).

### Step 12: Verdict

- **SHIP:** all four gates pass, every hook and every hook draft is general, and the score is 85 or more.
- **REVISE:** the gates pass, or their issues can be fixed with line edits, and the score is 70–84.
- **REWRITE:** the score is under 70, or a gate fails in a way line edits can't fix (the wrong story, or a hook that can't be supported).

## Severity

- **BLOCKER:** any gate failure: a false, unsourced or contradictory claim; a sensitivity violation; over the length budget; broken structure; a misleading hook.
- **MAJOR:** a hook that isn't general (it names a person, people, place or event, gives a date, or uses jargon); a hook draft that isn't general, or any draft labelled "too specific" or "rejected" (only general drafts should ever be written); a beat 2 that doesn't set up who, where and when; an unexplained name or term; a broken, unpaid or fake loop; a hook under 15/20; any "Next:" tease, "Part 2" line, series mention or call to watch another video (the film must end on its own payoff); a slow beat; a missing Sources or Newcomer check section; more than 10 names in the voiceover.
- **MINOR:** on-screen text style, wording polish, spelling consistency, small pacing issues.

## Report format

For one or two films, put the report in the reply. For three or more, write it to `<script name> Audit.md`, send the file, and give a short summary in the reply.

````markdown
# Script audit — <file> (<date>)
**Verdict:** <SHIP / REVISE / REWRITE> · Score <n>/100 · Gates: Structure <PASS/FAIL> · Length <PASS/FAIL> · Accuracy <PASS/FAIL> · Sensitivity <PASS/FAIL>

## Scorecard
| Film | Hook /20 | Loops /20 | Newcomer /20 | Value /15 | Virality /15 | Production /10 | Total | Verdict |
|---|---|---|---|---|---|---|---|---|

## Length
| Film | Words | Syllables | Est. speech | Budget | Status |
|---|---|---|---|---|---|

## Issues (most severe first)
- **[BLOCKER · Accuracy] Film 8, beat 1:** "Smallpox cut them in half" contradicts beat 7 (20,000 → about 6,800, which is two-thirds). **Fix:** "…Two in three Haudenosaunee died." (±0.0 s)
- **[MAJOR · Hook drafts] Film 7:** draft 4 names a continent, gives a date and is labelled "too specific". It should never have been written. **Fix:** replace it with a new general draft using a different formula, e.g. Disbelief + number: "Ninety-five percent of everything one colony sold was sugar. Enslaved people made it." (no time impact; drafts aren't voiced)
- **[MAJOR · Hook] Film 4, beat 1:** the hook names a people (the Aztecs), so it isn't general. **Fix:** "A hundred sixty-eight guys beat an empire of millions. Sounds fake? There's a reason.", with beat 2: "Those guys were Spanish soldiers led by Francisco Pizarro. The empire was the Inca, the biggest in the Americas, in today's Peru." (re-run the length check)
- **[MAJOR · Newcomer] Film 4, beat 2:** "Hernán Cortés invaded…" doesn't say who Cortés is. **Fix:** "In fifteen nineteen, Spanish conqueror Hernán Cortés invaded it, hunting for gold." (+1.1 s; offset by moving "Cuba" to the on-screen text, −0.8 s)
- **[MAJOR · Loops] Film 6, beats 4→14:** the disease is named only in the last beat, so newcomers lose the thread. **Fix:** reveal it in beat 6 ("It was syphilis…") and move the loop to "So where did it come from?", answered with three clues.
- **[MINOR · Production] Film 6, beat 8:** the sentence is a fragment ("So embarrassing, everyone…"). **Fix:** "So embarrassing that everyone blamed a neighbour…" (+0.2 s)

## Per film
### Film <n> — <title>
- **Keep:** <two or three strengths>
- **Transition table:** <13 rows>
- **Entity table:** <rows>
- **Cold-listen confusions:** <list, or none>
- **Claim ledger, five riskiest claims:** <claim — sources — status>
````

## Applying fixes (only when the user asks)

1. Apply blockers first, then majors, then minors, staying within the length budget (use the trimming ladder).
2. Bump the version number. Update each film's Flags (Changed / New / Kept), Newcomer check and Loop map, and the time table.
3. Re-run `script_audit.py` and the gate checks, and report the before → after scores.
4. Deliver the new file, and say in one line what changed.

## The audit script

Save this as `script_audit.py`. It uses only the Python standard library.

```python
#!/usr/bin/env python3
"""
script_audit.py - automated checks for 14-beat short-form history scripts.

Expected markdown format (one or more films per file):

  # Film <N> - <Title>
  Slug: ...
  ## Newcomer check / ## Hook drafts / ## Sources / ## Simplifications / flags
  | # | Voiceover | On screen |
  |---|---|---|
  | 1 | <voiceover> | <ON-SCREEN TEXT> |
  ...
  Loop map: ...

Usage:
  python3 script_audit.py SCRIPT.md [--baseline PREVIOUS.md] [--beats 14]
                          [--target 90] [--film N]

  --baseline  previous version: each film must be <= it in words, syllables, time
  --target    total seconds incl. beat gaps when there is no baseline (default 90)
  --film      audit only this film number

Films end on their own payoff: any "Next:" tease or next-part line is flagged.
"""
import argparse
import re
import unicodedata

SYL_PER_SEC = 4.3   # TTS speaking rate at 1.15x
STOP_S = 0.30       # pause per . ? ! : ;
COMMA_S = 0.10      # pause per comma or dash
GAP_S = 0.30        # silence between beats

GENZ_MARKERS = ["nobody tells you", "literally", "basically", "plot twist",
                "no, really", "not exactly", "yep", "rewind", "jackpot",
                "fumble", "not ready", "nobody was ready", "translation:",
                "sounds fake", "there's a reason", "guys", "pov", "imagine",
                "here's the thing", "for real", "main character"]
YEAR_WORDS = re.compile(
    r"\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)"
    r"[\s-]+(hundred|hundreds|oh|o|ten|eleven|twelve|thirteen|fourteen|fifteen|"
    r"sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|"
    r"seventy|eighty|ninety)", re.I)
BANNED_SLANG = ["no cap", "rizz", "skibidi", "body count", "it's giving",
                "bussin", "gyat", "sigma", "fanum", "delulu", "slay", "goated",
                "unalive"]
STARTERS = set("""The A An And But So Then In On At By For From To Of With
After Before When While Where Why How Who What Which That That's This These
Those It It's Its He She They We You I His Her Their Our Your Next One Two
Three Four Five Clue Meet Quick Rewind First Yep Today Back Nobody Everyone
Survivors Decades Imagine Wait Translation Not Almost Exactly Some Many Every
Each No Yes Now Here There Also Still Even Only Just Soon Later Meanwhile
Ten Whole Most Once Literally Basically Another Thus Down Up Out Over Under
Again Instead Finally Suddenly Eventually Worse Better Bigger Fewer More Less
Plot Sounds Name Picture""".split())
IGNORE = {"God", "Lord", "Jesus", "Christ"}
ORDINALS = {"First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh",
            "Eighth", "Great", "Elder", "Younger", "Conqueror", "Magnificent"}
CONNECTORS = {"of", "de", "da", "del", "van", "von", "la", "le"}
MONTHS = set("""January February March April May June July August September
October November December Monday Tuesday Wednesday Thursday Friday Saturday
Sunday""".split())
DEMONYMS = set("""Spanish French Dutch English Native Natives Indigenous African
Africans Italian Italians Portuguese Brazilian Brazilians European Europeans
American Americans Mexican Mexicans German Germans British Christian
Christians Protestant Protestants Catholic Catholics Chinese Japanese Indian
Indians Russian Russians Polish Greek Roman Romans""".split())
LOOP_OPENERS = ("but", "then", "so", "and", "that's when", "because",
                "which", "until", "except", "two:", "clue", "it was", "why")
REQUIRED = ["Slug:", "Format:", "Newcomer check", "Hook drafts", "Pick:",
            "Sources", "flags", "Loop map:"]
TOKEN = r"[A-Za-zÀ-ÖØ-öø-ÿ'’\-]+"
NEXT_RE = re.compile(r"\bnext\s*(:|→|->)|\bnext (part|episode|video|film)\b|"
                     r"\bpart (two|2)\b|\bfollow for\b", re.I)


def syllables(word):
    w = unicodedata.normalize("NFKD", word).encode("ascii", "ignore").decode().lower()
    w = re.sub(r"[^a-z]", "", w)
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    if w.endswith("ed") and not w.endswith(("ted", "ded")) and n > 1:
        n -= 1
    return max(n, 1)


def vo_stats(lines):
    text = " ".join(lines)
    words = text.replace("—", " ").replace("–", " ").split()
    syl = sum(syllables(w) for w in words)
    stops = len(re.findall(r"[.?!:;]", text))
    commas = text.count(",") + text.count("—") + text.count("–")
    speech = syl / SYL_PER_SEC + STOP_S * stops + COMMA_S * commas
    return {"words": len(words), "syl": syl, "stops": stops,
            "commas": commas, "speech": speech}


def parse(path):
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"(?m)^# Film\s+", text)
    films = {}
    if len(parts) == 1:
        parts = ["", "1 — (untitled)\n" + text]
    for block in parts[1:]:
        m = re.match(r"(\d+)", block)
        if not m:
            continue
        num = int(m.group(1))
        title = block.split("\n", 1)[0].strip()
        rows = re.findall(r"(?m)^\|\s*(\d+)\s*\|(.*?)\|(.*?)\|\s*$", block)
        beats = [(int(n), vo.strip(), os_.strip()) for n, vo, os_ in rows]
        films[num] = {"title": title, "block": block, "beats": beats}
    return films


def proper_nouns(beats):
    """First VO mention of capitalised words, sorted for the newcomer audit.

    Returns (names, group_words, start_terms):
      names       people, places, peoples, events: each needs a who/what/where tag
      group_words nationality/religion words (Spanish, Native...): usually clear
      start_terms capitalised only at sentence start (Smallpox, Sugar...):
                  terms; check that each is defined if a newcomer wouldn't know it
    """
    mid_caps, seqs = set(), []
    for n, vo, _ in beats:
        for sent in re.split(r"(?<=[.?!:;])\s+", vo):
            toks = re.findall(TOKEN + r"|[,;:—–()]", sent)
            seqs.append((n, toks))
            for i, t in enumerate(toks):
                if i > 0 and t[:1].isupper():
                    mid_caps.add(re.sub(r"['’]s$", "", t))
    seen, names, groups, terms = set(), [], [], []
    for n, toks in seqs:
        i = 0
        while i < len(toks):
            t = toks[i]
            base = re.sub(r"['’]s$", "", t)
            if (not t[:1].isupper() or base in MONTHS or base in IGNORE
                    or (i == 0 and base in STARTERS and base not in mid_caps)):
                i += 1
                continue
            name, j = [base], i + 1
            while j < len(toks):
                nxt = toks[j]
                if nxt[:1].isupper() and nxt not in MONTHS:
                    name.append(re.sub(r"['’]s$", "", nxt)); j += 1
                elif (j + 1 < len(toks) and toks[j + 1][:1].isupper()
                      and (nxt.lower() in CONNECTORS
                           or (nxt.lower() == "the" and toks[j + 1] in ORDINALS))):
                    name += [nxt, re.sub(r"['’]s$", "", toks[j + 1])]; j += 2
                else:
                    break
            # Leading nationality words ("English Christians") are group words.
            while name and name[0] in DEMONYMS:
                g = name.pop(0)
                if g not in seen:
                    seen.add(g); groups.append((g, n))
            full = " ".join(name)
            key = full.rstrip("s")
            if full and not any(key == s.rstrip("s") or full in s.split(" ") for s in seen):
                seen.add(full)
                if i == 0 and len(name) == 1 and base not in mid_caps:
                    terms.append((full, n))
                else:
                    names.append((full, n))
            i = j
    return names, groups, terms


def vo_mid_caps(beats):
    """Words capitalised mid-sentence anywhere in the voiceover (likely names)."""
    mid = set()
    for _, vo, _ in beats:
        for sent in re.split(r"(?<=[.?!:;])\s+", vo):
            for i, t in enumerate(re.findall(TOKEN, sent)):
                if i > 0 and t[:1].isupper():
                    mid.add(re.sub(r"['’]s$", "", t))
    return mid


def text_specifics(text, mid_caps):
    """Names, places or dates in a hook or hook draft. A general line has none.

    A capitalised word counts as a name if it is mid-sentence, or if it starts a
    sentence and also appears capitalised mid-sentence anywhere in the film's
    voiceover (so "Spain had..." is caught, "Explorers..." is not).
    """
    found = []
    for sent in re.split(r"(?<=[.?!:;])\s+", text):
        for i, t in enumerate(re.findall(TOKEN, sent)):
            base = re.sub(r"['’]s$", "", t)
            if not t[:1].isupper() or base in IGNORE or base in {"POV", "I"}:
                continue
            if i == 0 and (base in STARTERS or base not in mid_caps):
                continue
            found.append(base)
    issues = []
    if found:
        issues.append("names/places: " + ", ".join(dict.fromkeys(found)))
    if YEAR_WORDS.search(text) or re.search(r"\b1\d{3}s?\b", text):
        issues.append("a date or century")
    return issues


def hook_specifics(beats):
    """Names, places or dates in the hook (beat 1)."""
    if not beats:
        return []
    return text_specifics(beats[0][1], vo_mid_caps(beats))


def draft_issues(block, beats):
    """All four hook drafts must be general. None may be too specific or rejected."""
    m = re.search(r"(?s)## Hook drafts[^\n]*\n(.*?)(?=\n## |\Z)", block)
    if not m:
        return []
    sec, mid, issues, count = m.group(1), vo_mid_caps(beats), [], 0
    if re.search(r"too specific|rejected", sec, re.I):
        issues.append("a draft is labelled 'too specific' or 'rejected'")
    for line in sec.splitlines():
        if not line.startswith("- ") or line.startswith("- Pick"):
            continue
        q = re.search(r'"(.*)"', line)
        if not q:
            continue
        count += 1
        spec = text_specifics(q.group(1), mid)
        if spec:
            issues.append(f"draft {count} not general ({'; '.join(spec)})")
    if count != 4:
        issues.append(f"{count} drafts (expected 4)")
    return issues


def os_issues(os_text):
    issues = []
    bare = re.sub(r"\([^)]*\)", "", os_text)
    bad = [t for t in re.findall(r"[A-Za-zÀ-ÿ'’.]+", bare)
           if re.search(r"[a-zà-ÿ]", t)
           and not re.fullmatch(r"(vs|c\.|x|s|’s|'s)", t)]
    if bad:
        issues.append("not ALL CAPS: " + ", ".join(bad[:4]))
    if len(bare.split()) > 14:
        issues.append(f"long on-screen text ({len(bare.split())} words)")
    return issues


def audit_film(num, film, args, base=None):
    beats = film["beats"]
    vo = [b[1] for b in beats]
    st = vo_stats(vo)
    total = st["speech"] + GAP_S * max(len(beats) - 1, 0)
    out = [f"\n## Film {film['title']}"]
    warn = []

    nums = [b[0] for b in beats]
    if len(beats) != args.beats:
        warn.append(f"STRUCTURE: {len(beats)} beats (expected {args.beats})")
    if nums != list(range(1, len(nums) + 1)):
        warn.append(f"STRUCTURE: beat numbers not sequential: {nums}")

    line = (f"Words {st['words']} · syllables {st['syl']} · stops {st['stops']} · "
            f"commas {st['commas']} · est. speech {st['speech']:.1f}s · "
            f"est. total with gaps {total:.1f}s")
    out.append(line)
    if base:
        b = vo_stats([x[1] for x in base["beats"]])
        out.append(f"Baseline: words {b['words']} · syllables {b['syl']} · "
                   f"est. speech {b['speech']:.1f}s")
        for key, label in (("words", "words"), ("syl", "syllables"), ("speech", "speech time")):
            if st[key] > b[key] + (0.05 if key == "speech" else 0):
                warn.append(f"LENGTH: {label} over baseline ({st[key]:.1f} > {b[key]:.1f})")
    elif total > args.target + 2:
        warn.append(f"LENGTH: est. total {total:.1f}s over target {args.target}s")

    out.append("\n| # | Words | Signal into next beat | Notes |\n|---|---|---|---|")
    for idx, (n, v, o) in enumerate(beats):
        w = len(v.replace("—", " ").split())
        notes = []
        if re.search(r"\d", v):
            notes.append("digits in VO (spell numbers out)")
        sym = sorted(set(re.findall(r"[%&/~+=→#$@*_<>\[\]{}()]", v)))
        if sym:
            notes.append("symbols in VO: " + " ".join(sym))
        if any(0x1F300 <= ord(c) <= 0x1FAFF or 0x2600 <= ord(c) <= 0x27BF for c in v):
            notes.append("emoji in VO")
        for s in re.split(r"(?<=[.?!])\s+", v):
            if len(s.split()) > 22:
                notes.append(f"long sentence ({len(s.split())} words)")
        if w > 28:
            notes.append("slow beat (>28 words)")
        if re.search(r"\b(\w+)\s+\1\b", v, re.I):
            notes.append("repeated word")
        notes += os_issues(o)
        nxt = beats[idx + 1][1].lower() if idx + 1 < len(beats) else ""
        if idx + 1 == len(beats):
            signal = "END: " + ("'Next:' tease, remove it" if NEXT_RE.search(v + " " + o) else "closed")
        elif v.rstrip().endswith(("?", ":")) or v.rstrip().endswith(("…", "...")):
            signal = "question/colon"
        elif nxt.startswith(LOOP_OPENERS):
            signal = "next opens with connective"
        else:
            signal = "CHECK manually"
        out.append(f"| {n} | {w} | {signal} | {'; '.join(notes) or 'ok'} |")

    hook = beats[0][1] if beats else ""
    hw = len(hook.split())
    first = re.split(r"(?<=[.?!])\s+", hook.strip())[0] if hook else ""
    if len(first.split()) > 14:
        warn.append(f"HOOK: first sentence {len(first.split())} words (land the shock in <= 14)")
    if hw > 22:
        warn.append(f"HOOK: {hw} words in beat 1 (max 22)")
    spec = hook_specifics(beats)
    if spec:
        warn.append("HOOK NOT GENERAL: " + "; ".join(spec) +
                    " (use everyday words in beat 1; name who/where/when in beat 2)")
    for issue in draft_issues(film["block"], beats):
        warn.append("HOOK DRAFTS: " + issue + " (write only general drafts)")
    gz = [m for m in GENZ_MARKERS if m in hook.lower()]
    out.append(f"\nHook: {hw} words · Gen Z markers: {', '.join(gz) or 'none (check voice)'}")
    full_vo = " ".join(vo).lower()
    bad = [s for s in BANNED_SLANG if s in full_vo]
    if bad:
        warn.append("SLANG: avoid " + ", ".join(bad))
    q = sum(v.count("?") for v in vo)
    out.append(f"Questions in VO: {q} (one loop tool among several; 1-3 is typical)")
    teases = [n for n, v, o in beats if NEXT_RE.search(v) or NEXT_RE.search(o)]
    if teases:
        warn.append(f"ENDING: 'Next:' tease or next-part line in beat(s) {teases} "
                    "(end on the film's own payoff instead)")

    names, groups, terms = proper_nouns(beats)
    out.append(f"\nNames at first VO mention ({len(names)}): confirm each has a who/what/where tag there:")
    out += [f"- beat {n}: {name}" for name, n in names]
    if groups:
        out.append("Group words (usually self-explanatory): " +
                   ", ".join(f"{g} (b{n})" for g, n in groups))
    if terms:
        out.append("Capitalised only at sentence start (names or terms; check each): " +
                   ", ".join(f"{t} (b{n})" for t, n in terms))
    if len(names) > 10:
        warn.append(f"NEWCOMER: {len(names)} names in VO (aim <= 10); describe extras and move the names to on-screen text")

    for req in REQUIRED:
        if req.lower() not in film["block"].lower():
            warn.append(f"FORMAT: missing section '{req}'")
    src = re.search(r"(?s)## Sources(.*?)(\n## |\Z)", film["block"])
    if src and "http" not in src.group(1):
        warn.append("SOURCES: no URLs listed")

    out.append("\nWarnings:" if warn else "\nWarnings: none")
    out += [f"- {w}" for w in warn]
    return out, warn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--baseline")
    ap.add_argument("--beats", type=int, default=14)
    ap.add_argument("--target", type=float, default=90.0)
    ap.add_argument("--film", type=int)
    args = ap.parse_args()
    films = parse(args.script)
    base = parse(args.baseline) if args.baseline else {}
    print(f"# Automated audit: {args.script}")
    print(f"Time model: syllables/{SYL_PER_SEC}/s + {STOP_S}s per stop + "
          f"{COMMA_S}s per comma; beat gaps {GAP_S}s. An estimate for comparing versions.")
    all_warn = 0
    for num in sorted(films):
        if args.film and num != args.film:
            continue
        lines, warn = audit_film(num, films[num], args, base.get(num))
        all_warn += len(warn)
        print("\n".join(lines))
    print(f"\nTotal warnings: {all_warn}")


if __name__ == "__main__":
    main()
```