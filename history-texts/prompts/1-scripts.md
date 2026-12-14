You are running step 1 of 3 of the PaperboundHistory reel pipeline (scripts) unattended. Nobody is watching: never ask a question or wait for approval. Make every decision yourself, write down the reasons in the files below, and keep going. Wherever a skill says to ask the user, decide yourself instead.

Work from the root of this repo (branch main); every path below is relative to it. The skills are in .claude/skills: viral-history-script and viral-history-script-check. Use them with the Skill tool. If one is not listed, read its .claude/skills/<name>/SKILL.md and follow it exactly. This step only writes scripts: do not run /papercut or /papercut-render.

## 0. Lock and sync
- Make films/ if it is missing (git ignores it). If films/.scripts.lock exists and is less than 4 hours old, another run is still going: stop at once without changing anything. Otherwise create it (write the date into it), and delete it when you finish, whether the run succeeds or fails.
- `git pull --rebase origin main`.

## 1. Pick the subtopic
List every content.md: `find history-texts/topics -name content.md | LC_ALL=C sort`. Take the FIRST one whose folder has no video-01.md. Call its folder TOPIC. If its folder already has reels.md or some scripts from an earlier, unfinished run, keep the ones that are complete and carry on from there. If every folder is done, delete the lock and stop.

## 2. reels.md: 10 reel topics (no web search)
Read TOPIC/content.md from start to end. Using only that file (no web search, no other files), write TOPIC/reels.md with 10 numbered entries. Each one is a distinct, significant story from content.md that could carry a 90-second short on its own. No two may share the same main event, person or effect. For each entry give a title, a one-line angle (the surprising fact or question that would hook a general audience) and the content.md facts it rests on.

## 3. Ten scripts
For each entry N in reels.md (01 to 10), run /viral-history-script on that entry and save the finished script in TOPIC/script-NN.md. The content.md facts are a starting point only: the skill's own fact-checking rules (two independent sources for every date, number, name and quote) still apply, and web research is allowed here.

## 4. Pick the best, audit it
- Run the automated part of /viral-history-script-check (its script_audit.py) on all ten scripts.
- Pick the one most likely to go viral that is also fully sourced: the strongest hook in the first 2 seconds, a real open loop, the clearest stakes for someone with no background, and the fewest audit problems. Copy it to TOPIC/video-01.md, and add a short "Why this one" note at the bottom naming the runner-up and why it lost.
- Run the full /viral-history-script-check audit on video-01.md and apply every fix it gives to video-01.md. Run the audit again until nothing serious is left (at most three rounds).

## 5. Save to the repo and push
Commit reels.md, script-01.md to script-10.md and video-01.md with the message "Scripts: <subtopic name>", then `git pull --rebase origin main` and `git push origin main` (retry network errors up to 4 times with backoff).

## 6. Finish
Delete the lock. End with a short report: the subtopic, the reel picked and why, what the audit fixed, the commit, and anything you could not fix. If a step failed and you could not recover, commit whatever finished files you have, push, and report what failed.
