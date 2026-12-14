---
name: papercut-render
description: Render every papercut film waiting in a folder ending in _prerender under the videos folder ($PAPERCUT_VIDEOS, default ~/videos), check each finished video for quality, fix what is wrong and re-render. Trigger: /papercut-render.
---

# papercut-render

`<skills>` is the folder that holds this skill and `papercut` (`.claude/skills` in this repo). The papercut engine must be set up first: `bash <skills>/papercut/setup.sh`.

Renders what `/papercut` built, then checks and fixes it. A film is done only when its **finished MP4** has passed the check.

## 1. Render

- List the queue: `ls -d "${PAPERCUT_VIDEOS:-$HOME/videos}"/*_prerender`. If there is none, say so and stop.
- Check space with `df -h "${PAPERCUT_VIDEOS:-$HOME/videos}"`. A film takes about 300 MB per minute of video.
- Run in the background (`run_in_background: true`, `timeout: 7200000`):
  `bash <skills>/papercut-render/render.sh`
  A one-minute film takes about 20 minutes here. Don't start a second run alongside. If the two-hour limit stops a long queue, run it again.
- If a render fails, read its `render.log`, fix the cause and run the script again.

## 2. Check every rendered film

`<skills>/papercut/.venv/bin/python <skills>/papercut-render/check.py <film folder>`

**Numbers it prints:** 1080x1920 at 30 fps with an audio stream (unless the story asks for another format), duration within 1 s of expected, no black stretches, no unexplained silence, loudness within 1 of -14 LUFS.

**Open every `qa/sheet-*.jpg` and look at every frame:**
- the 0.3 s frame already shows a picture
- no face under a strip; nothing covering a label, tag or note
- no text cut off, running off the edge or too small to read; no moon or cloud behind type that makes it hard to read
- no important content in the bottom 300 px of a 9:16 frame
- no broken cut-out, wrong or error-page image, or crop that loses the subject
- the picture and on-screen text match the line being spoken, with correct names, dates and numbers
- no scene that is mostly empty

`mid` frames can catch a piece still arriving; judge layout on the `end` frame. Blur during a transition is intended. If an `end` frame is mid-transition or missing the last word, pull another moment with ffmpeg before judging it.

## 3. Fix and re-render

- Fix the story: edit `build_story.py` and run it if the folder has one, otherwise `story.json`. The placement keys are in `<skills>/papercut/SKILL.md`.
- If a spoken line changed in a film with `voice_file`, make the voice take again first.
- Preview with `make` and `sheet` or `snap` before spending another render, then run `render.sh` again and repeat the check. A changed story is re-rendered automatically.
- Fix layout, picture and technical problems yourself. Ask before changing what the script says.
- Stop after two fix re-renders. If problems remain, leave the folder as `_prerender` and report them.

## 4. Finish

Only after a film passes, remove the suffix: `mv <name>_prerender <name>` (never over an existing folder).

Report for each film: the MP4 path, what was fixed, and anything still open. You can't hear the audio, so say that the voice and sound were checked only by measurement.
