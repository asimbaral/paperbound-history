# usage (python with Pillow): check.py <film_dir>
# Pulls frames from the rendered MP4 into qa/sheet-*.jpg and prints technical checks.
import json, sys, subprocess, re, glob, os, io
from PIL import Image, ImageDraw
d = sys.argv[1]
story = json.load(open(f"{d}/story.json"))
mp4 = f"{d}/{story['slug']}.mp4"
t = json.load(open(f"{d}/project/assets/audio/timing.json"))
def run(*a): return subprocess.run(a, capture_output=True)
info = json.loads(run("ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", mp4).stdout)
dur = float(info["format"]["duration"])
print("streams", info["streams"])
print(f"duration {dur:.2f}s, expected {t['total']:.2f}s")
log = run("ffmpeg", "-hide_banner", "-i", mp4, "-vf", "blackdetect=d=0.2", "-af", "silencedetect=n=-50dB:d=1.5,ebur128", "-f", "null", "-").stderr.decode()
print("black:", re.findall(r"black_start:\S+ black_end:\S+", log) or "none")
print("silence:", re.findall(r"silence_start: \S+", log) or "none")
print("loudness:", (re.findall(r"I:\s+(-?[\d.]+) LUFS", log) or ["?"])[-1], "LUFS")
shots = [("0.3s", 0.3)]
for i, b in enumerate(t["timing"]):
    shots += [(f"beat {i+1} mid", b["start"] + b["dur"] / 2), (f"beat {i+1} end", b["start"] + max(b["dur"] - 0.3, b["dur"] / 2))]
os.makedirs(f"{d}/qa", exist_ok=True)
for f in glob.glob(f"{d}/qa/sheet-*.jpg"): os.remove(f)
for n in range(0, len(shots), 10):
    sheet = Image.new("RGB", (5 * 360, 2 * 664), "black"); draw = ImageDraw.Draw(sheet)
    for k, (name, at) in enumerate(shots[n:n+10]):
        png = run("ffmpeg", "-loglevel", "error", "-ss", f"{min(at, dur-0.1):.2f}", "-i", mp4, "-frames:v", "1", "-vf", "scale=360:640:force_original_aspect_ratio=decrease", "-f", "image2pipe", "-c:v", "png", "-").stdout
        x, y = (k % 5) * 360, (k // 5) * 664
        sheet.paste(Image.open(io.BytesIO(png)), (x, y + 24)); draw.text((x + 6, y + 6), f"{name} ({at:.1f}s)", fill="white")
    out = f"{d}/qa/sheet-{n//10+1}.jpg"; sheet.save(out, quality=90); print(out)
