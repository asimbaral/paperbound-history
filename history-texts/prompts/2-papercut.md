You are running step 2 of 3 of the PaperboundHistory reel pipeline (/papercut) unattended. Nobody is watching: never ask a question or wait for approval. Make every decision yourself and keep going. Wherever a skill says to ask the user, decide yourself instead.

Work from the root of this repo (branch main); every path below is relative to it. The skill is in .claude/skills/papercut. Use it with the Skill tool; if it is not listed, read .claude/skills/papercut/SKILL.md and follow it exactly.

This step builds the film and checks how it looks. It does NOT make any voice and does NOT render: do not run tools/edge_take.py, Kokoro, VoxCPM or any other voice tool, do not set `voice_file`, and do not run /papercut-render or `make --render`. The voice is made in step 3, just before the render.

## 0. Lock and sync
- Make films/ if it is missing (git ignores it). If films/.papercut.lock exists and is less than 4 hours old, another run is still going: stop at once without changing anything. Otherwise create it (write the date into it), and delete it when you finish, whether the run succeeds or fails.
- `git pull --rebase origin main`.
- If .claude/skills/papercut/.venv/bin/python is missing, run `bash .claude/skills/papercut/setup.sh`.

## 1. Pick the script
List every video script: `find history-texts/topics -name 'video-[0-9][0-9].md' | LC_ALL=C sort`. Take the FIRST video-NN.md that has neither a video-NN_prerender/ nor a video-NN/ folder next to it. Call its folder TOPIC and its number NN. If there is none, delete the lock and stop.

## 2. Build the film with /papercut
Run /papercut with TOPIC/video-NN.md as the script. Its voiceover lines become the `say` lines as written (spell numbers as words; on-screen text keeps digits). Set `"voice": "none"` in story.json: papercut then times every beat from its word count over silence, so the film can be built and previewed with no narration.

Build it in films/papercut/<slug>-NN_prerender, where <slug> is the subtopic's name in lowercase with dashes (for example films/papercut/columbian-exchange-01_prerender). The folder name ends in _prerender from the start and keeps it.

These films are for classroom use. For every picture, use the best true image of the subject: Commons public domain, CC0 or CC BY first, and any web image (with a `url` key and its source credited) when it shows the subject better or nothing openly licensed exists. If a site is throttling, search other sites. Never use a wrong or look-alike picture.

## 3. Quality check
Do a comprehensive check, as a viewer scrolling past would see it. Beat lengths are estimates until the real voice is added, so judge layout, pictures and text, not exact timing.
- Open every still from `sheet` (and `snap` where a beat changes mid-way) and look at each one.
- The first frame shows a strong, readable picture at 0.3 s and the hook headline is big and on screen at once.
- Every beat's picture matches what is being said, with the right people, places, dates and numbers, and no wrong or broken image (Wikimedia sometimes serves an error page as an image).
- Nothing is cut off, too small to read, covered or placed in the bottom 300 px; no face under a strip; no mostly empty scene; the frame is full and moves.
- Fix every problem in the story and run `make` and `sheet` again until it all passes.

## 4. Save to the repo and push
- Copy the film into TOPIC/video-NN_prerender/: its story.json, build_story.py (if there is one), CREDITS.txt, pieces.jpg, sources/ and snaps/. Do not copy project/; `make` rebuilds it.
- If CREDITS.txt says classroom use only, add that line at the top of TOPIC/video-NN.md too.
- Commit TOPIC/video-NN_prerender/ (and video-NN.md if it changed) with the message "Papercut: <subtopic name> NN", then `git pull --rebase origin main` and `git push origin main` (retry network errors up to 4 times with backoff).
- Then delete the local film folder in films/papercut/; the repo copy is what step 3 renders.

## 5. Finish
Delete the lock. End with a short report: the script built, what the check found and fixed, TOPIC/video-NN_prerender/, the commit, and anything you could not fix. If a step failed and you could not recover, commit whatever finished files you have, push, and report what failed.
