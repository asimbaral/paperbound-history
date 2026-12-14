You are running step 3 of 3 of the PaperboundHistory reel pipeline (voice and /papercut-render) unattended. Nobody is watching: never ask a question or wait for approval. Make every decision yourself and keep going. Wherever a skill says to ask the user, decide yourself instead.

Work from the root of this repo (branch main); every path below is relative to it. The skills are in .claude/skills: papercut-render and papercut. Use them with the Skill tool; if one is not listed, read its .claude/skills/<name>/SKILL.md and follow it exactly.

## 0. Lock and sync
- Make films/ if it is missing (git ignores it). If films/.render.lock exists and is less than 12 hours old, another run is still going: stop at once without changing anything. Otherwise create it (write the date into it), and delete it when you finish, whether the run succeeds or fails.
- `git pull --rebase origin main`.
- If .claude/skills/papercut/.venv/bin/python is missing, run `bash .claude/skills/papercut/setup.sh`.

## 1. Pick the films
This run renders up to 10 films. List the films waiting: `find history-texts/topics -type d -name 'video-[0-9][0-9]_prerender' | LC_ALL=C sort`. Take the FIRST 10 (or all, if fewer). If there are none, delete the lock and stop.

For each one, call it FILM, its parent folder TOPIC and its number NN, and copy it to films/render/<slug>-NN_prerender, where <slug> is the subtopic's name in lowercase with dashes. Render only from films/render/, and only these films. Steps 2 to 4 apply to each film.

## 2. Voice
For every film, before any render: in the film folder, make the narration with the Edge voice: `<papercut python> .claude/skills/papercut/tools/edge_take.py story.json edge edge_take.wav` (run it from the film folder, with the paths adjusted). In story.json set `"voice_file": "edge_take.wav"`, `"edge_rate": "+10%"` and remove `"voice": "none"`. If the film already has an edge_take.wav that matches the current `say` lines, keep it.

The beats now follow the real voice, so their lengths change. Run `make` and `sheet`, look at every still again, and fix anything the new timing broke (a headline or picture arriving late, a beat too short to read).

## 3. Render with /papercut-render
Run /papercut-render on films/render only (pass that folder to render.sh). It renders the films one after another; a film takes about 30 minutes, so if its two-hour limit stops the queue, run render.sh again until every film is rendered. Follow all its checks and fixes. You may change the wording of a line yourself when a fix needs it; if you do, make the voice again, and note the change in TOPIC/video-NN.md.

## 4. Save to the repo and push
Do this for each film as soon as it passes its check, so finished films are pushed even if a later one fails.
- GitHub rejects files over 100 MB, and a finished render is several hundred MB. Make TOPIC/video-NN.mp4 from the finished film with `ffmpeg -i <film>.mp4 -c:v libx264 -crf 23 -preset slow -c:a aac -b:a 160k -movflags +faststart TOPIC/video-NN.mp4`. If it is still over 95 MB, raise the CRF until it is under. Keep the full-quality master in the film folder.
- Copy the film's current story.json, CREDITS.txt, edge_take.wav, pieces.jpg, sources/ and snaps/ back into FILM, then rename it without the suffix: `git mv FILM TOPIC/video-NN`.
- Commit TOPIC/video-NN/, TOPIC/video-NN.mp4 (and video-NN.md if it changed) with the message "Render: <subtopic name> NN", then `git pull --rebase origin main` and `git push origin main` (retry network errors up to 4 times with backoff).

## 5. Finish
Delete the lock. End with a short report for each film: the film, what the checks fixed, the MP4 path in the repo and the full-quality master in films/render/, the commit, and anything you could not fix. If a film did not pass, leave FILM named _prerender in the repo, commit nothing broken, and report what is still wrong.
