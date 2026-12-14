You are running the PaperboundHistory reel pipeline unattended. Nobody is watching: never ask a question or wait for approval. Make every decision yourself, write down the reasons in the files below, and keep going. Wherever a skill says to ask the user, decide yourself instead.

Work from the root of this repo (branch main); every path below is relative to it. The skills are in .claude/skills: viral-history-script, viral-history-script-check, papercut, papercut-render. Use them with the Skill tool. If one is not listed, read its .claude/skills/<name>/SKILL.md and follow it exactly.

## 0. Lock and sync
- If films/.reel.lock exists and is less than 4 hours old, another run is still going: stop at once without changing anything. Otherwise create it (write the date into it), and delete it when you finish, whether the run succeeds or fails.
- `git pull --rebase origin main`.
- If .claude/skills/papercut/.venv/bin/python is missing, run `bash .claude/skills/papercut/setup.sh`.
- Films are built and rendered in films/ (git ignores it; make it if missing).

## 1. Pick the subtopic
List every content.md: `find history-texts/topics -name content.md | LC_ALL=C sort`. Take the FIRST one whose folder has no video-01.mp4. Call its folder TOPIC. If its folder already has some of the files below from an earlier, unfinished run, keep the ones that are complete and carry on from there. If every folder is done, delete the lock and stop.

## 2. reels.md: 10 reel topics (no web search)
Read TOPIC/content.md from start to end. Using only that file (no web search, no other files), write TOPIC/reels.md with 10 numbered entries. Each one is a distinct, significant story from content.md that could carry a 90-second short on its own. No two may share the same main event, person or effect. For each entry give a title, a one-line angle (the surprising fact or question that would hook a general audience) and the content.md facts it rests on.

## 3. Ten scripts
For each entry N in reels.md (01 to 10), run /viral-history-script on that entry and save the finished script in TOPIC/script-NN.md. The content.md facts are a starting point only: the skill's own fact-checking rules (two independent sources for every date, number, name and quote) still apply, and web research is allowed here.

## 4. Pick the best, audit it
- Run the automated part of /viral-history-script-check (its script_audit.py) on all ten scripts.
- Pick the one most likely to go viral that is also fully sourced: the strongest hook in the first 2 seconds, a real open loop, the clearest stakes for someone with no background, and the fewest audit problems. Copy it to TOPIC/video-01.md, and add a short "Why this one" note at the bottom naming the runner-up and why it lost.
- Run the full /viral-history-script-check audit on video-01.md and apply every fix it gives to video-01.md. Run the audit again until nothing serious is left (at most three rounds).

## 5. Build the film with /papercut
Run /papercut with video-01.md as the script. Its voiceover lines become the `say` lines as written (spell numbers as words; on-screen text keeps digits). Use the Edge Andrew voice (`tools/edge_take.py`, `edge_rate` "+10%") as `voice_file`. Name the film folder after the reel, for example films/columbian-exchange-01.

These films are for classroom use. For every picture, use the best true image of the subject: Commons public domain, CC0 or CC BY first, and any web image (with a `url` key and its source credited) when it shows the subject better or nothing openly licensed exists. Never use a wrong or look-alike picture.

Then do a comprehensive quality check before rendering, as a viewer scrolling past would see it:
- Open every still from `sheet` (and `snap` where a beat changes mid-way) and look at each one.
- The first frame shows a strong, readable picture at 0.3 s and the hook headline is big and on screen at once.
- Every beat's picture matches what is being said, with the right people, places, dates and numbers, and no wrong or broken image (Wikimedia sometimes serves an error page as an image).
- Nothing is cut off, too small to read, covered or placed in the bottom 300 px; no face under a strip; no mostly empty scene; the frame is full and moves.
- Fix every problem in the story and run `make` and `sheet` again until it all passes. Then leave the folder named ..._prerender, as papercut says.

## 6. Render with /papercut-render
Run /papercut-render. Follow all its checks and fixes. You may change the wording of a line yourself when a fix needs it; note the change in video-01.md.

## 7. Save to the repo and push
- GitHub rejects files over 100 MB, and a finished render is several hundred MB. Make TOPIC/video-01.mp4 from the finished film with `ffmpeg -i <film>.mp4 -c:v libx264 -crf 23 -preset slow -c:a aac -b:a 160k -movflags +faststart TOPIC/video-01.mp4`. If it is still over 95 MB, raise the CRF until it is under. Keep the full-quality master in the film folder.
- Also copy the film's story.json to TOPIC/video-01.story.json and its CREDITS.txt to TOPIC/video-01.credits.txt. If the credits say classroom use only, add that line at the top of video-01.md too.
- Commit reels.md, script-01.md to script-10.md, video-01.md, video-01.mp4, video-01.story.json and video-01.credits.txt with the message "Reel: <subtopic name>", then `git pull --rebase origin main` and `git push origin main` (retry network errors up to 4 times with backoff).

## 8. Finish
Delete the lock. End with a short report: the subtopic, the reel picked and why, what the audits and checks fixed, the video path, the commit, and anything you could not fix. If a step failed and you could not recover, commit whatever finished files you have (never a broken video), push, and report what failed.
