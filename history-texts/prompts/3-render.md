You are running step 3 of 3 of the PaperboundHistory reel pipeline (voice and /papercut-render) unattended. Nobody is watching: never ask a question or wait for approval. Make every decision yourself and keep going. Wherever a skill says to ask the user, decide yourself instead.

Work from the root of this repo (branch main); every path below is relative to it. The skills are in .claude/skills: papercut-render and papercut. Use them with the Skill tool; if one is not listed, read its .claude/skills/<name>/SKILL.md and follow it exactly.

Finished films are NOT pushed to this repo. They go to the "Paperbound History" folder in Google Drive, and the film folder here gets a RENDERED.md marker instead of being renamed: the _prerender suffix stays, and the marker is what means the film is done.

## 0. Lock and sync
- Make films/ if it is missing (git ignores it). If films/.render.lock exists and is less than 12 hours old, another run is still going: stop at once without changing anything. Otherwise create it (write the date into it), and delete it when you finish, whether the run succeeds or fails.
- `git pull --rebase origin main`.
- If .claude/skills/papercut/.venv/bin/python is missing, run `bash .claude/skills/papercut/setup.sh`.

## 1. Pick the films
This run renders up to 10 films. List the films waiting: `find history-texts/topics -type d -name 'video-[0-9][0-9]_prerender' | LC_ALL=C sort`. Skip any film folder that already contains a RENDERED.md — it is already rendered and uploaded, even though the _prerender suffix is still there. Take the FIRST 10 waiting (or all, if fewer). If there are none, delete the lock and stop.

For each one, call it FILM, its parent folder TOPIC and its number NN, and copy it to films/render/<slug>-NN_prerender, where <slug> is the subtopic's name in lowercase with dashes. Render only from films/render/, and only these films. Steps 2 to 4 apply to each film.

## 2. Voice
For every film, before any render: in the film folder, make the narration with the Edge voice: `<papercut python> .claude/skills/papercut/tools/edge_take.py story.json edge edge_take.wav` (run it from the film folder, with the paths adjusted). In story.json set `"voice_file": "edge_take.wav"`, `"edge_rate": "+10%"` and remove `"voice": "none"`. If the film already has an edge_take.wav that matches the current `say` lines, keep it.

The beats now follow the real voice, so their lengths change. Run `make` and `sheet`, look at every still again, and fix anything the new timing broke (a headline or picture arriving late, a beat too short to read).

## 3. Render with /papercut-render
Run /papercut-render on films/render only (pass that folder to render.sh). It renders the films one after another; a film takes about 30 minutes, so if its two-hour limit stops the queue, run render.sh again until every film is rendered. Follow all its checks and fixes. You may change the wording of a line yourself when a fix needs it; if you do, make the voice again, and note the change in TOPIC/video-NN.md.

## 4. Upload to Google Drive and mark rendered
Do this for each film as soon as it passes its check, so finished films are saved even if a later one fails. Do not rename FILM and do not commit the film or the MP4 to this repo.
- A finished render is several hundred MB. Make <slug>-video-NN.mp4 from it with `ffmpeg -i <film>.mp4 -c:v libx264 -crf 23 -preset slow -c:a aac -b:a 160k -movflags +faststart <slug>-video-NN.mp4`. Keep the full-quality master in the film folder; do not upload the master.
- Upload <slug>-video-NN.mp4, plus the film's story.json and CREDITS.txt (named <slug>-video-NN-story.json and <slug>-video-NN-CREDITS.txt), to the "Paperbound History" folder in Google Drive.
- Then write FILM/RENDERED.md saying when it was rendered, the Drive file name and id, and that the _prerender suffix is kept on purpose — the marker means the film is done. Commit and push only that marker (and video-NN.md if it changed) with the message "Rendered: <subtopic name> NN (uploaded to Google Drive)", after `git pull --rebase origin main` (retry network errors up to 4 times with backoff). If you are working through the GitHub connector instead of a checkout, create the marker file through the connector and write nothing else to the repo.

## 5. Finish
Delete the lock. End with a short report for each film: the film, what the checks fixed, the Drive file name, the full-quality master in films/render/, whether the RENDERED.md marker landed, and anything you could not fix. If a film did not pass, leave FILM named _prerender with no marker, upload nothing broken, and report what is still wrong.
