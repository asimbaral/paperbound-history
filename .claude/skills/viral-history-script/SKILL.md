---
name: "viral-history-script"
description: "Write viral, fact-checked 90-second history short scripts: 14-beat voiceover/on-screen table with a general Gen Z hook, newcomer context, beat-to-beat open loops, sources and a closing payoff."
---

# Viral History Short Script

Write short-form history films (TikTok, Reels, Shorts) that a total beginner understands on one listen, that are true down to the last number, and that are built to be watched to the end, rewatched and shared.

Use this skill for any history explainer script in the 14-beat `| # | Voiceover | On screen |` format: new or revised, one film or a whole series. To audit a finished script, use the companion skill `viral-history-script-check`.

## The standard

A script is done only when all four are true:

1. **It hooks.** The first sentence lands a true, surprising fact in 14 words or fewer, in everyday words anyone gets with zero background (no names, places, dates or jargon), and opens a question the film answers late. Beat 2 then sets up the context.
2. **It holds, then lands.** Every beat ends on something unresolved that the next beat pays off, and the film ends closed, on its own payoff. No "Next:" teases.
3. **It teaches.** Someone who knows no history can say what happened, how or why, and why it matters, after one watch with the sound on.
4. **It's true.** Every number, date, name and quote traces to two independent sources, hedges are kept, and nothing in the hook, voiceover and on-screen text contradicts anything else.

Virality never buys an exception to 3 or 4. A hook the film doesn't deliver kills retention and trust.

## House defaults (use unless the user says otherwise)

| Setting | Default |
|---|---|
| Format | 9:16, 14 beats, about 90 s total |
| Voiceover length | about 200–225 words, 300–335 syllables, estimated speech up to about 86 s |
| Voice | Confident Trumpet (avocado_v2:casper) at 1.15x speed, 0.30 s pauses between beats |
| Music | Satie Gymnopédie No.1+3, gain 0.08, ducked -12 dB. Paper foley kept |
| Spelling | Match the series. The Columbian Exchange series uses British spelling (neighbour, travelled, labour, fuelled, defence) |
| Audience | Gen Z first-time learners, watching with sound on and with sound off |
| Deliverable | One Markdown file, `<Series> Films <A>-<B> Scripts v<N>.md`, in the template below |

## Inputs

Ask only for what you can't infer. If the user is away, take the defaults, state your assumptions at the top of the file, and carry on.

1. The topic of each film, the series name and the film numbers.
2. The film order in the series, so facts, spelling and wording stay consistent from film to film.
3. Any earlier version. It becomes the **length baseline** and the **message anchor**: keep its hook, story order and meaning unless the user asks for changes.
4. Source material from the user (textbook lists, notes). Treat it as claims to verify, not as facts. Textbook lists in this series contained wrong dates and figures.
5. Spec overrides (voice, length, spelling, platform).

## Workflow

Follow these steps in order. Don't open the template or write beats until Steps 1 and 2 are done.

### Step 1: Build the fact base

Keep a **claim ledger**; it feeds the Sources and Flags sections. Record every candidate fact with source 1, source 2 (independent), its range or hedge, and your confidence.

- Prefer encyclopedias (Britannica, Encyclopedia.com, World History Encyclopedia, The Canadian Encyclopedia), museum, university and government pages, and academic books and articles. Use Wikipedia to find sources, not as the only support for a key number.
- These need **two independent sources**: every number and date in the voiceover or on-screen text; every quote, with its exact wording; who worked for whom and who was allied with whom; any "first", "only", "last" or "biggest" claim; and anything in the hook.
- Keep the conservative framing: "about", "up to", "may have", "most likely", "one of".
- If you can't verify something, cut it, hedge it, or put it in Flags marked UNVERIFIED. Never put an unverified number in the hook.

**Pitfall checks.** Each of these is a real error caught in this series.

1. **Conflation.** A quote attached to the wrong event. Winthrop's 1629 "miraculous plague" was the 1616–19 epidemic, not the 1633 smallpox. Check each quote's date against the event it's attached to.
2. **Allegiance.** Who served whom, and who fought whom. Staden worked at a Portuguese fort, and the Tupinambá were enemies of the Portuguese and allies of the French. A draft had him on a Spanish expedition with the Tupinambá against Spain.
3. **Hook vs body numbers.** A hook said smallpox "cut them in half" while the body said 20,000 → 6,800 (two-thirds). The hook must use the body's numbers.
4. **Date drift between beats.** One beat said 1494 and another said "two years before Naples" (1495).
5. **Range vs point.** "Between 1600 and 1650" is not "by 1600".
6. **Chronology vs causation.** Don't write "so X happened" if X began before its supposed cause. (The African trade began around 1550, before the 1562 epidemic.)
7. **Overclaiming evidence.** A skeleton with treponemal disease is not confirmed syphilis. A source saying "likely" can't become a certainty in the voiceover.
8. **Implied intent.** "Spain's weapon" implies germ warfare. Disease spread was not deliberate.
9. **Superlatives.** Verify "first", "only", "last" and "biggest", or hedge them ("last major", "one of").
10. **Disputed exact dates.** When sources disagree on a year, give the decade ("in the fifteen fifties").

### Step 2: Find the spine

Write one sentence for each of these before writing any beats:

- **Message:** what the viewer remembers. ("Smallpox broke the Aztec and Inca empires before Spain's soldiers did.")
- **Surprise:** what a newcomer believes that the film overturns. ("Spain just steamrolled them.")
- **General version of the surprise:** the same surprise in everyday words, with no names, places or dates. ("A hundred sixty-eight guys beat an empire of millions.") This becomes the hook.
- **Mechanism:** the how or why, in plain words. ("No one had immunity, so whole families fell sick at once, with no one left to fight or nurse them.")
- **Human stakes:** a number made personal, a quote, or a named person.
- **Payoff line:** a quotable closing sentence that answers the hook.

If you can't write all five, research more or narrow the topic.

### Step 3: Hook (beat 1)

Rules:

- The first sentence lands the shock in **14 words or fewer**. The whole beat is **22 words or fewer** (10–18 is ideal).
- It's **true and sourced**. The shock comes from the fact, not from exaggeration.
- It **opens a loop** that the film pays off late (beat 9 or later, or in the payoff). Never answer it in beats 1 or 2.
- **It's general.** No proper nouns (people, peoples, nations, countries, continents, regions, cities, events), no dates or centuries, and no jargon. Use everyday words anyone understands with zero background: guys, people, an empire, a country, a colony, a disease, a plague, a mountain of silver, a hat trend, a prisoner, settlers, explorers. The shock comes from a number, a paradox or a reversal, not from a name. Refer to diseases in general terms too ("a disease", "a plague", "deadly germs"). This rule is non-negotiable and covers every draft, not just the pick: never write a hook draft with a name, a place, a date or jargon in it, not even as a rejected option.
- **Beat 2 sets up the context.** Straight after the hook, say who, where and when, ideally by tying the hook's general words to the specifics: "Those guys were Spanish soldiers led by Francisco Pizarro." / "That country was Spain." / "That colony was Brazil." / "It hit Native peoples of New England, today's northeastern US…"
- The Gen Z voice comes from rhythm and well-worn phrases, not obscure slang.
- The tone matches the topic (see the tone rules below).

Hook formulas, tested in this series. Every example below is general:

| Formula | Example |
|---|---|
| Disbelief + number | "A hundred sixty-eight guys beat an empire of millions. Sounds fake? There's a reason." |
| Paradox + Gen Z tag | "A country had a literal mountain of silver and still went bankrupt four times. How do you fumble that?" |
| Reverse flow | "Explorers carried deadly germs to a whole new world. One disease sailed back, and nobody was ready." |
| "Basically" reframe | "For a century, one colony was basically a giant sugar factory. And it ran on enslaved people." |
| Absurd but true + "No, really." | "A hat trend and a plague fuelled a ninety-year war. No, really." |
| Their own words + "Literally." | "A plague killed up to nine in ten people. The settlers who came next called it a miracle. Literally." |
| Plot twist | "He thought he was about to be eaten. Plot twist: his captor was the one who lost everything." |
| Blame game | "This disease was so embarrassing, everyone blamed it on the neighbours." |
| Imagine | "Imagine losing two out of every three people you know. Then going to war over beaver fur." |
| POV | "POV: you find a mountain of silver, and it makes your country poorer." (Never cast the viewer as the perpetrator of an atrocity.) |

Myth-bust ("Nobody tells you…") and quiz hooks only work if the rest of the line is general too.

**Think in everyday words from the start.** Don't write a specific hook and then fix it; write it general the first time.

| Instead of… | Write |
|---|---|
| a person's name | "guys", "a prisoner", "a king", "one man" |
| a people or empire | "an empire", "a nation" |
| a country or colony | "a country", "one colony" |
| continents, oceans, regions | "explorers", "a whole new world", "across the ocean" |
| a named group (Puritans, Pilgrims) | "the settlers", "the newcomers" |
| a date or century | a duration ("for a century", "in two years") or nothing |
| a disease's name | "a disease", "a plague", "deadly germs" |

The names, places and dates go in beat 2 and later.

**Process.** Write four drafts, each with a different formula, and make every one of them general. Never generate a too-specific draft, not even to reject it. Before writing a draft down, check it for names, places, dates and jargon; if an idea only works with a name in it, rewrite it in everyday words or drop it. Every draft must also pass the tone rules below, so don't write a draft you'd reject. Score the four drafts 0–2 on shock, truth, curiosity gap, Gen Z voice and length. Pick the highest and record it with a one-sentence reason. Keep all four in the file under plain formula labels, with no "too specific" or "rejected" labels; the runners-up often become later lines or titles.

**Gen Z vocabulary (safe for TTS):** nobody tells you · literally · basically · plot twist · no, really · not exactly · yep · rewind · hit the jackpot · fumble · not ready · nobody was ready · translation: · sounds fake? · there's a reason · guys · POV: · imagine · here's the thing.

**Never use:** no cap, rizz, skibidi, gyat, sigma, fanum, delulu, bussin, slay, goated, "it's giving", "unalive", or "body count" (it has a sexual double meaning). Gaming slang that states no fact ("infinite money glitch") can be a draft but never the pick.

**Tone rules:**

- Economics, quirky or absurd topics: playful tags are fine in the hook and mid-film ("fumble", "hit the jackpot", "pricey").
- Mass death, slavery, war, abuse: the shock comes from facts and from the perpetrators' own words. Use Gen Z markers only as neutral framing ("Literally.", "No, really.", "Plot twist" for a change of perspective). Never joke about victims, and never use slang to describe suffering.

### Step 4: Beat map (14 beats, one job each)

| Beat | Job | Words |
|---|---|---|
| 1 | Hook: shock + open loop | 10–22 |
| 2 | Context setup: tie the hook's general words to who, where and when, with identity tags ("Those guys were…", "That country was…") | 14–23 |
| 3 | Status quo or first tension ("Spain was losing.") | 12–20 |
| 4 | Complication arrives; ends on a cliffhanger | 12–18 |
| 5 | Definition: what it is, in plain words | 12–20 |
| 6 | Mechanism: why it worked or hurt | 12–20 |
| 7 | First consequence (concrete: a number or a person) | 10–18 |
| 8 | Turn or re-hook ("But…", a question) | 10–20 |
| 9 | Escalation: a second wave, a new place, bigger stakes | 14–22 |
| 10 | Second consequence | 10–18 |
| 11 | Peak fact (the biggest number, the key quote) | 10–18 |
| 12 | Human cost or killer detail | 10–20 |
| 13 | Close the loop: a callback to the hook, or the bigger picture | 8–16 |
| 14 | Payoff: the line that answers the hook, the most quotable words in the film, said last | 8–16 |

- Re-hook around beats 4–6 and again around beats 8–10. Viewers tend to drop off at about 30% and 60% of a video.
- Put the emotional peak in beats 9–12.
- Never put two beats of pure context back to back without tension.
- The map is flexible (you can use a clue structure or a numbered list), but every beat needs a job and the count stays at 14.

### Step 5: Open-loop chain

Every beat ends on something unresolved that the next beat resolves or deepens. The hook's loop resolves late.

| Tool | Ends beat N with | Beat N+1 opens with |
|---|---|---|
| Question | "So who dug it out?" | "Native men, forced into mine work…" |
| Cliffhanger "but" | "Spain was losing." | "But one sick man had already landed…" |
| Incomplete reveal | "He was carrying smallpox." | "Smallpox is a deadly virus…" |
| Numbered reasons | "…for two reasons. One: new hunting grounds." | "Two: …" |
| Clues | "So where did it come from?" | "Clue one… Clue two… Clue three…", then the verdict |
| Escalation | "…the starving city fell." | "And smallpox kept moving south…" |
| "That's when" | "…up to half the people there may have died." | "That's when Francisco Pizarro showed up…" |
| One-word sting | "Almost nothing came back. Almost." | the exception |
| Mini-mystery | "Then a sickness reached the coast." | "It was smallpox." |

Avoid fake loops (teasing something that's never delivered), loops that are never paid off, questions answered in the same beat, and more than about four questions (it starts to feel gimmicky). Under each script, write a **loop map** line: `Loop map: 1 → 12 (…) · 3 → 4 (…) · … · 13 → 14 (…).` The film ends closed: never add a "Next:" tease, a "Part 2" line or a call to watch another video.

### Step 6: Newcomer pass (the step most often skipped)

Assume the listener knows no history, no geography and no old words, and hasn't seen any other film in the series.

At the **first voiceover mention** of every person, people or nation, place, institution, event, and technical or archaic term, add an **identity tag of six words or fewer** that answers who, what or where.

| Type | Pattern | Examples |
|---|---|---|
| Person | role + motive, or title-style | "Spanish conqueror Hernán Cortés … hunting for gold"; "Spain's king, Philip the Second"; "a German soldier-for-hire named Hans Staden"; "another Spanish conqueror, Francisco Pizarro" |
| People or nation | what + where | "the Haudenosaunee, also called the Iroquois: a league of five Native nations in what's now upstate New York"; "the Tupi, the coast's Native people" |
| Place | the modern name | "their capital, today's Mexico City"; "Potosí, a silver mountain in today's Bolivia" |
| Group | a plain description | "the Puritans, strict English Christians"; "the Pilgrims, the settlers of the first Thanksgiving" |
| Term | a definition in the voiceover | "That's called inflation."; "no one in the Americas had ever had it. So their bodies had no defence." (immunity); "the Atlantic slave trade: people captured in Africa and sold in the Americas" |
| Archaic word | a modern word, or a gloss | dear → expensive; Neapolitan → Naples; after a quote: "Translation: the land is ours." |
| So what | the consequence a newcomer cares about | "That's why Brazilians speak Portuguese." |

- **Fewer names, each one explained.** Names the story doesn't need become descriptions in the voiceover, and the name moves to the on-screen text: "their new emperor" with CUITLÁHUAC on screen; "four more nations" with PETUN 1650 / NEUTRAL 1651 / …; "One captain… Another" with CAPT. JOHN UNDERHILL / CAPT. JOHN MASON. Aim for 10 or fewer named entities in the voiceover.
- Tag the first mention only. Later mentions use the short name.
- **Cold-listen test:** read the voiceover top to bottom as a 14-year-old who missed every history class. Every "who's that?", "where's that?" or "what does that word mean?" is a defect. Fix it.
- **Sound-only test:** the voiceover makes complete sense without the on-screen text.
- **Mute test:** the on-screen text alone carries the key numbers, dates and names.
- Under each film, write a **Newcomer check** list: each entity → its tag exactly as said in the voiceover, plus "On screen only: …".

### Step 7: Write the voiceover (TTS rules)

- Write numbers and years as words: "fifteen nineteen", "sixteen oh three", "one hundred sixty-eight", "ninety-five percent". No digits, %, &, /, ~, +, →, parentheses or emoji.
- Keep most sentences to 6–16 words, and none over 22. Each full stop, colon or question mark adds about 0.30 s of TTS pause, and each comma about 0.10 s, so use them for rhythm, not by habit.
- Use concrete verbs, the active voice and one idea per sentence. Show cause with "so" or "because".
- **Quotes:** name the speaker ("Winthrop wrote:"), quote a short clause verbatim, then gloss it if the wording is archaic. Never invent dialogue. Keep the full wording in Sources.
- Attribute self-reported or contested claims: "he wrote", "Staden believed".
- Keep the sources' hedges in the voiceover: "most likely", "up to", "may have", "about".
- If a name might trip the TTS (diacritics, long Indigenous names), keep it, but add a phonetic hint in Flags.
- Keep the series spelling consistent.

### Step 8: On-screen text

- ALL CAPS, one or two short lines (about 8 words a line, and no more than about 14 words in total). Digits are fine here (1519, 50%, 20,000 → 7,000).
- It has four jobs: reinforce the hook ("FUMBLED THE BAG?!", "NO, REALLY."); carry the dates, exact numbers and names cut from the voiceover; show definitions ("TITLE = OWNERSHIP", "HATH = HAS"); and give map and visual cues in parentheses, "(map: Mexico)". It never shows a "NEXT →" card.
- It never contradicts the voiceover: same numbers, same hedges ("UP TO 50% — ESTIMATES VARY").
- **Visual ethics:** no graphic victim photos, no sensational atrocity images (for example, the cannibal-feast engravings), and no images of people in chains. Use maps, engravings of places, objects and number cards.

### Step 9: Length budget

- **New script:** about 90 s in total. That means about 200–225 voiceover words, 300–335 syllables, and estimated speech of 80–86 s, plus 13 × 0.30 s of beat gaps.
- **Revision:** each film must be at or under the previous version in words, syllables **and** estimated speaking time (pauses included). Added context has to be paid for with cuts elsewhere.
- **Estimate:** speech (s) = syllables ÷ 4.3 + 0.30 × stops (. ? ! : ;) + 0.10 × (commas and dashes). Total = speech + 0.30 × 13. This compares versions; it doesn't predict the render. Always tell the user to render one film and check its real length before doing the rest.
- **Trimming ladder.** Work down the list in order, and stop once you're under budget:
  1. Move dates, exact numbers, secondary names and spellings to the on-screen text.
  2. Replace names the story doesn't need with descriptions.
  3. Merge fragments into fewer sentences. Each full stop removed saves about 0.3 s.
  4. Cut double endings and points made twice.
  5. Swap long words for short ones ("justification" → "excuse"; after the first mention, "the Haudenosaunee" → "they").
  6. Drop filler connectives ("Quick context:", "Then,") unless they carry a loop.

  **Never cut** identity tags, hedges, the hook's loop, the payoff, or the core of a quote.
- To measure, use the audit script in `viral-history-script-check` if that skill is available. Otherwise use this counter: save it as `count_vo.py` and run `python3 count_vo.py SCRIPT.md`.

```python
import re, sys, unicodedata

def syl(w):
    w = unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().lower()
    w = re.sub(r"[^a-z]", "", w)
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    if w.endswith("ed") and not w.endswith(("ted", "ded")) and n > 1:
        n -= 1
    return max(n, 1)

text = open(sys.argv[1], encoding="utf-8").read()
for block in re.split(r"(?m)^# Film\s+", text)[1:]:
    vo = [r[1] for r in re.findall(r"(?m)^\|\s*(\d+)\s*\|(.*?)\|(.*?)\|\s*$", block)]
    t = " ".join(vo)
    words = t.replace("—", " ").split()
    s = sum(syl(w) for w in words)
    stops = len(re.findall(r"[.?!:;]", t))
    commas = t.count(",") + t.count("—")
    speech = s / 4.3 + 0.30 * stops + 0.10 * commas
    total = speech + 0.30 * (len(vo) - 1)
    print(f"Film {block.split(chr(10))[0]} | beats {len(vo)} | words {len(words)} | "
          f"syllables {s} | speech {speech:.1f}s | total {total:.1f}s")
```

### Step 10: Ending

The film ends closed, on its own payoff. **Never add a "Next:" tease, a "Part 2" line, a mention of the series, or any call to watch another video**, in the voiceover or on screen.

- **Beat 13, close the loop:** a callback that answers the hook's question, or the bigger picture, so the viewer feels the question has been answered. ("So how do you fumble a silver mountain? Inflation, wars, debt." / "So yes, a hat trend and a plague really did fuel a ninety-year war." / "Across the Americas, the germs often arrived before the armies." / "Brazil still has the most people of African descent outside Africa.")
- **Beat 14, the payoff:** the line that answers the hook, said last because it's the most quotable. ("Spain won the battles. But smallpox broke the empires first." / "They called it a miracle. It was an excuse." / "Spain got rich in silver, and poor in everything silver couldn't buy." / "Behind every big number is a family like this.")
- A film can put both jobs in beat 14 ("Disease went one way, almost. This was the one that sailed back.") and use beat 13 for its last piece of evidence.

### Step 11: Sensitivity and value

- State violence plainly, with sourced numbers. No gore, and no jokes at victims' expense.
- Respect living peoples. Say when a nation survives ("their nation lives on today"). Use a people's own name, and give the colonial name as a tag or on screen (the voiceover says "the Wendat"; the screen shows "HURON").
- Use contested terms (for example, genocide) only if the sources use them. Otherwise state the facts.
- Attribute sensational self-reported claims, such as cannibalism, instead of asserting them, and don't illustrate them.
- No invented names, dialogue or composite characters. Say when something is unknown ("We don't even know their names").
- **Value check:** after one watch, the viewer can answer what happened, how or why, and why it matters today.

### Step 12: Self-audit, then deliver

1. Run `viral-history-script-check` if it's available; otherwise go through the checklist below. Fix every blocker and major issue.
2. Fill in the time-check table at the top of the file.
3. Deliver the .md file. In the reply, say in 2–4 sentences what was made or changed and any fact corrections, and remind the user to render one film and compare its length before doing the rest.
4. **Revisions:** bump the version number and keep earlier fact fixes. In each film's Flags, mark entries **Changed** (vs the earlier version or the source list), **New** (new claims or wording, and their basis) or **Kept** (earlier flags still in force).

## Output template (follow exactly)

````markdown
# <Series> — Films <A>–<B>: Full Scripts (v<N>)

Films <A>–<B> <built or rebuilt> <date> <from v<N-1>>. Production spec: <voice line>. <music line>. Format: 9:16. <foley line>.

## What changed in v<N>
- **<Theme>:** <one or two sentences>.

## Time check (voiceover only, v<N-1> → v<N>)
| Film | Words | Syllables (est.) | Speaking time (est.) |
|---|---|---|---|
| <n> | <old> → <new> | <old> → <new> | <old> s → <new> s |

How the time is estimated: syllables at about 4.3 per second (1.15x TTS), plus 0.30 s per full stop, colon or question mark and 0.10 s per comma. Beat gaps are the same in both versions and left out. Render one film and check it against its earlier length before doing the rest.

---

# Film <n> — <Title>

Slug: <nn>-<kebab-title>
Format: 9:16, 14 beats, about 90 seconds. Voice: <voice> at <speed>, <pause> pauses between beats.
Music: <music>. <foley>.

v<N>: <two or three sentences: what this version does and why>.

## Newcomer check
- <Entity> → "<identity tag exactly as said in the voiceover>"
- On screen only: <names, dates and numbers moved off the voiceover>

## Hook drafts (four, all general, Gen Z / shock, internal)
- <Formula>: "<general draft>"
- <Formula>: "<general draft>"
- <Formula>: "<general draft>"
- <Formula>: "<general draft>"
- Pick: <formula>. <why: shock, truth, loop>.

## Sources
- <Publisher or author, "Title">: <the facts used, paraphrased>. <URL>

## Simplifications / flags
- Changed: <what changed from the earlier version or source list, and why>
- New: <new claims or wording, and their basis>
- Kept: <earlier flags still in force>

## Script — voiceover | on screen

| # | Voiceover | On screen |
|---|---|---|
| 1 | <hook> | <ON-SCREEN TEXT> |
| … | … | … |
| 14 | <payoff: the line that answers the hook> | <PAYOFF ON SCREEN> |

Loop map: 1 → <n> (<hook question> → <payoff>) · <n> → <n+1> (<what's left open> → <how it's paid off>) · … · 13 → 14 (<callback> → <payoff>).
````

## Worked example: Film 4 (approved v7)

**Newcomer check:** the hook's "guys" → "Spanish soldiers led by Francisco Pizarro" · the hook's "empire of millions" → "the Inca, the biggest in the Americas, in today's Peru" · Aztecs → "another empire … in today's Mexico" · Hernán Cortés → "Spanish conqueror … hunting for gold" · capital → "today's Mexico City" · smallpox → "a deadly virus no one in the Americas had ever had" · immunity → "Their bodies had no defence." · allies → "Native warriors who wanted the Aztecs gone" · On screen only: Tenochtitlán, Cuba, Cuitláhuac, Huayna Cápac, 62 horses, 1532, August 1521.

| # | Voiceover | On screen |
|---|---|---|
| 1 | A hundred sixty-eight guys beat an empire of millions. Sounds fake? There's a reason. | 168 GUYS VS AN EMPIRE OF MILLIONS?! / SOUNDS FAKE. |
| 2 | Those guys were Spanish soldiers led by Francisco Pizarro. The empire was the Inca, the biggest in the Americas, in today's Peru. | 1532 — FRANCISCO PIZARRO VS THE INCA EMPIRE (map: Andes, today's Peru) |
| 3 | The reason started years earlier, with another empire: the Aztecs, in today's Mexico. | REWIND → THE AZTEC EMPIRE (map: Mexico) |
| 4 | In fifteen nineteen, Spanish conqueror Hernán Cortés invaded it, hunting for gold. | 1519 — HERNÁN CORTÉS, CONQUISTADOR + A FEW HUNDRED SOLDIERS |
| 5 | By June fifteen twenty, the Aztecs had driven his men from their capital, today's Mexico City. Spain was losing. | JUNE 1520 — DRIVEN OUT OF TENOCHTITLÁN (TODAY'S MEXICO CITY) |
| 6 | But one sick man had already landed with Spanish troops, carrying smallpox, a deadly virus no one in the Americas had ever had. | ONE SICK MAN FROM CUBA / SMALLPOX: KILLED ~3 IN 10 |
| 7 | Their bodies had no defence. Whole families fell sick at once, with no one left to fight or nurse them. | ZERO IMMUNITY / AUTUMN 1520 |
| 8 | Thousands died, including their new emperor. When Cortés returned with Native warriors who wanted the Aztecs gone, the starving city fell. | EMPEROR CUITLÁHUAC DEAD / AUGUST 1521 — CITY FALLS |
| 9 | And smallpox kept moving south, ahead of any army, to the Inca. | SMALLPOX → SOUTH TO THE INCA (map) |
| 10 | It killed their emperor and his heir, and his sons went to war over the throne. | HUAYNA CÁPAC + HEIR DEAD → CIVIL WAR |
| 11 | By fifteen thirty-two, up to half the people there may have died. | UP TO 50% — ESTIMATES VARY |
| 12 | So when Pizarro's hundred sixty-eight men showed up, the empire was already broken. | 168 MEN, 62 HORSES / AN EMPIRE ALREADY BROKEN |
| 13 | Across the Americas, the germs often arrived before the armies. | GERMS FIRST, ARMIES SECOND |
| 14 | Spain won the battles. But smallpox broke the empires first. | SMALLPOX STRUCK FIRST |

Loop map: 1 → 12 ("168 guys beat an empire of millions? There's a reason." → "the empire was already broken") · 2 → 3 (the reason is held back → "The reason started years earlier…") · 5 → 6 ("Spain was losing" → "But one sick man…") · 6 → 7 ("a deadly virus no one … had ever had" → "no defence") · 8 → 9 (the city falls → "smallpox kept moving south") · 11 → 12 (up to half dead → Pizarro's men face a broken empire) · 13 → 14 (germs before armies → the payoff).

**Lessons from this film's earlier drafts:**

| Earlier draft | Problem | Final |
|---|---|---|
| A hook that named a people (v4) | Not general: a newcomer may not know who they were | Only general drafts are written. The pick: "A hundred sixty-eight guys beat an empire of millions. Sounds fake? There's a reason.", then beat 2: "Those guys were Spanish soldiers led by Francisco Pizarro…" |
| "One hundred and sixty-eight men toppled an empire of millions." (v2 hook, followed by an Aztec beat) | The setup jumped to a different empire, so a newcomer was lost | The same number idea, but beat 2 sets up the Inca and beat 3 says why the story rewinds ("The reason started years earlier…") |
| "Quick setup: in fifteen nineteen, Hernán Cortés invaded the Aztec Empire." | Doesn't say who Cortés is or why he came | "…Spanish conqueror Hernán Cortés invaded it, hunting for gold." |
| "It killed thousands, including the new emperor, Cuitláhuac, three months into his reign." | A name the newcomer doesn't need, costing time | "…thousands died, including their new emperor." with CUITLÁHUAC on screen |

## Pre-delivery checklist

- [ ] 14 beats in a `| # | Voiceover | On screen |` table, numbered 1–14.
- [ ] Hook: general (no names, places, dates or jargon); first sentence 14 words or fewer, beat 22 words or fewer; true and sourced; opens a loop paid off at beat 9 or later. Four general drafts are recorded with the pick, and no too-specific or rejected draft appears anywhere in the file.
- [ ] Beat 2 sets up who, where and when, tying the hook's general words to the specifics.
- [ ] Every beat hands off a loop. The loop map is written. No fake or unpaid loops.
- [ ] Every name and term is tagged at its first voiceover mention. 10 or fewer names in the voiceover. The cold-listen, sound-only and mute tests pass.
- [ ] Every number, date, quote and allegiance has two sources. The hook's numbers match the body's. Dates are the same everywhere. All ten pitfall checks are done.
- [ ] Hedges are kept. Quotes are verbatim, with archaic wording glossed. Contested claims are attributed.
- [ ] The voiceover has no digits, symbols or emoji, no sentence over 22 words, and no beat over about 28 words.
- [ ] The on-screen text is ALL CAPS, short, consistent with the voiceover, and carries the names and dates moved off it.
- [ ] Within the length budget (words, syllables, estimated time), and the time table is filled in.
- [ ] The film ends closed: beat 13 closes the hook's loop and beat 14 is the payoff. No "Next:" tease, "Part 2" line, series mention or call to watch another video, in the voiceover or on screen.
- [ ] Sensitivity rules are met, and the visual notes follow them.
- [ ] Every section is present: Slug, Format, Music, version note, Newcomer check, Hook drafts (four plus the pick), Sources with URLs, Simplifications / flags (Changed / New / Kept), Script table, Loop map.