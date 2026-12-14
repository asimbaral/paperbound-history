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
Use the same Muse voice as the earlier Columbian Exchange films: Confident Trumpet (voice id avocado_v2:casper) at 1.15x speed. Not the Edge voice, and not Whisper. For every film, before any render: make the narration beat by beat with `/opt/hatch/bin/tts speak --output <beat.wav> --voice avocado_v2:casper --speed 115 --format wav --text-stdin` (the beat's `say` line on stdin), check the printed JSON really says avocado_v2:casper, convert each beat to 24000 Hz mono, and join them with 0.25 s of silence at the start and 0.30 s between beats into confident-take.wav in the film folder. In story.json set `"voice_file": "confident-take.wav"` and remove `"voice": "none"` and any edge_voice/edge_rate fields. If the film already has a confident-take.wav that matches the current `say` lines, keep it; an existing edge_take.wav does not count — remake the voice with casper.

The beats now follow the real voice, so their lengths change. Run `make` and `sheet`, look at every still again, and fix anything the new timing broke (a headline or picture arriving late, a beat too short to read).

## 3. Render with /papercut-render
Run /papercut-render on films/render only (pass that folder to render.sh). It renders the films one after another; a film takes about 30 minutes, so if its two-hour limit stops the queue, run render.sh again until every film is rendered. Follow all its checks and fixes. You may change the wording of a line yourself when a fix needs it; if you do, make the voice again, and note the change in TOPIC/video-NN.md.

## 4. Upload to Google Drive and mark rendered
Do this for each film as soon as it passes its check, so finished films are saved even if a later one fails. Do not rename FILM and do not commit the film or the MP4 to this repo.
- The uploaded MP4 must be under 10 MB. Make video-NN.mp4 from the finished film with `ffmpeg -i <film>.mp4 -c:v libx264 -crf 28 -preset slow -c:a aac -b:a 96k -movflags +faststart video-NN.mp4`, check the size, and raise the CRF (cap the video bitrate or scale down if needed) until it is under 10,000,000 bytes. Verify before uploading. Keep the full-quality master in the film folder; do not upload the master.
- Write captions.txt for the film: a short posting caption in plain text — the hook line first, then one or two short sentences of payoff/context from the story, then a few relevant hashtags. Under ~600 characters, no textbook/series/part labels.
- Mirror this repo's structure in Drive: upload into `Paperbound History/<Period>/<Topic>/<Subtopic>/video-NN/` using the exact folder names from FILM's path (without the _prerender suffix), so Drive looks like history-texts/topics does here. Upload video-NN.mp4, captions.txt, story.json and CREDITS.txt into that folder.
- Then write FILM/RENDERED.md saying when it was rendered, the Drive path, and that the _prerender suffix is kept on purpose — the marker means the film is done. Commit and push only that marker (and video-NN.md if it changed) with the message "Rendered: <subtopic name> NN (uploaded to Google Drive)", after `git pull --rebase origin main` (retry network errors up to 4 times with backoff). If you are working through the GitHub connector instead of a checkout, create the marker file through the connector and write nothing else to the repo.

## 5. Finish
Delete the lock. End with a short report for each film: the film, what the checks fixed, the Drive path and MP4 size, the full-quality master in films/render/, whether the RENDERED.md marker landed, and anything you could not fix. If a film did not pass, leave FILM named _prerender with no marker, upload nothing broken, and report what is still wrong.
