Collect the textbook's own words about ONE subtopic. You only choose paragraphs; a script copies them. Never summarize, rewrite or retype book text.

Subtopic folder: {FOLDER}
Book: /root/paperbound-history/history-texts/book (Part */Chapter */Section/content.md; one paragraph per line)
Picks file to write: {PICKS}

Use only the Read, Write and Bash tools (plus handing back your final answer). NEVER call any tool whose name starts with mcp__ — no sessions, messages, reminders, triggers or docs tools — not even to test or look at one. This task is entirely local files.

Steps
1. Read preview.md in the subtopic folder to understand the subtopic. It is not a source.
2. Find EVERY paragraph where the book defines or sums up the subtopic (search its name; check the Part Overview as well as the chapter) and read them all. Different ones name different things, so combine them. Pick all of these paragraphs for "What it was". Write down EVERY item any of them or the preview names (each thing, disease, crop, animal, commodity, material, people, person, place or event). Include items the preview leaves out but the book names.
3. Search for all of those items with:  python3 /root/paperbound-history/history-texts/search.py term1 term2 term3 ...
   Run it in several small groups so you can read every result line. Use plain words (smallpox, horse, tariff), not the subtopic's name only.
4. Trace the effects. For EACH item on your list separately, ask: what did it change, for whom, where, then and generations later? Who gained power or wealth from it, who lost, what new way of life, economy, conflict or labor system came from it? Search for those too, and check earlier and later chapters, where effects usually appear. Do not stop at deaths from the most obvious effect. Before writing the picks file, write {PICKS}.items with one row per item:
   item | search terms you ran | file:line of each effect paragraph, or NONE
   Search each major item ON ITS OWN (one search.py call for it, with its synonyms), and read the sections its hits point to. An item that appears in a definition paragraph still needs its own search: a one-line mention in an overview is not its effect. Write NONE only after reading the hits.
   Every file:line in that list must end up in the picks file unless it fails the tests below.
   Read each promising section file with the Read tool and judge the whole paragraph, not the search snippet.
5. Write the picks file, one line per file per section:
   What it was | Part .../Chapter .../NN - Name/content.md | 12,14,20-22
   Impact | Part .../Chapter .../NN - Name/content.md | 31
   "What it was" = what happened and how, including the book's definitions and how each major item was obtained, produced or first moved. "Impact" = what changed because of it. Impact should usually be the larger section.
6. Run: python3 /root/paperbound-history/history-texts/extract.py {PICKS} "{FOLDER}"
7. Read the resulting content.md from top to bottom. Remove picks that do not belong, add anything missing, and run the script again.

What to pick
- Scope and size: run `readlink -f "{FOLDER}"` to see the Period (years) and topic this subtopic belongs to. Stay with that period's events and their direct consequences; similar events from other eras belong to other subtopics. Aim for 10-30 paragraphs and never exceed 35. If you have more, keep the most informative and drop the rest.
- Pick a paragraph if a good part of it is about this subtopic or an effect of it, even if it never names the subtopic. An effect from long after the subtopic's period counts ONLY if that paragraph (or the one right before it) says the thing was new, came from the subtopic, or came from the other side (for example "European horses"), or shows the first peoples to take it up. A much later industry or boom that merely uses the same animal, crop or material does not count.
- Apply this test to every pick: "If this subtopic had not happened, would this paragraph's main point be different?" If not, leave it out. Background about life before the subtopic, and general narrative about explorers, colonies or markets, fails the test.
- Do not pick: paragraphs that only mention it in passing while being about something else; glossary entries, page references, review questions, timelines, bare headings or bare caption titles; chapter-preview sentences that say what will be covered but give no facts.
- Captions and primary-source quotes that give real facts are fine.
- Drop a paragraph as a duplicate ONLY if every fact and item in it already appears in another pick. A summary that names even one extra thing stays.
- A paragraph that is partly about something else still gets picked if it holds a relevant fact found in no other pick, for example how something first arrived.

No web search, nothing from memory. Change no file except the picks file and content.md (through the script).

Reply with only: paragraph counts, items with no effect found in the book, and anything you were unsure about.
