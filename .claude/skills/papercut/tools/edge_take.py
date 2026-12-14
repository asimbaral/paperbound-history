# usage: edge_take.py story.json <work dir> <out.wav>
# /// script
# dependencies = ["edge-tts"]
# ///
# Make one Edge TTS take of the whole story: one mp3 per beat, joined with a short gap.
import time, json, sys, subprocess, edge_tts, os
story = json.load(open(sys.argv[1])); out = sys.argv[2]
voice = story.get("edge_voice", "en-US-AndrewMultilingualNeural")
os.makedirs(out, exist_ok=True)
files = []
for i, b in enumerate(story["beats"]):
    f = f"{out}/b{i:02d}.mp3"
    for k in range(5):
        try:
            edge_tts.Communicate(b["say"], voice, rate=story.get("edge_rate", "+0%")).save_sync(f); break
        except Exception as e:
            print("retry", i, k, type(e).__name__, flush=True); time.sleep(3 * (k + 1))
    else:
        raise SystemExit(f"beat {i} failed")
    w = f[:-4] + ".wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse", "-ar", "24000", "-ac", "1", w], check=True)
    files.append(w)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.35", f"{out}/gap.wav"], check=True)
with open(f"{out}/list.txt", "w") as l:
    for f in files:
        l.write(f"file '{os.path.abspath(f)}'\nfile '{os.path.abspath(out)}/gap.wav'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-ar", "24000", "-ac", "1", sys.argv[3]], check=True)
print("ok", sys.argv[3])
