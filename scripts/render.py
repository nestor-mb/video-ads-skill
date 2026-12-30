#!/usr/bin/env python3
"""Cut the footage, add the captions and lay the narration on top.

    python render.py PROJECT [--only 01,02]

script as a list  -> one line per scene; each scene grows if its line needs more time
script as a text  -> one continuous narration; long pauses are shortened, then it is sped up a little if needed
Output: vertical 1080x1920 mp4 at 30 fps, narration at -16 LUFS.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from common import ads, brand, duration, ffmpeg, fingerprint, lines, outputs, selected, voice_file

SR, W, H, FPS = 48000, 1080, 1920, 30
LEAD, TAIL, MAX_SPEED = 0.12, 0.30, 1.12


def caption(text, b, out, y=330, size=72):
    im = Image.new("RGBA", (W, H))
    if text:
        d = ImageDraw.Draw(im)
        font = ImageFont.truetype(b.get("font", "DejaVuSans-Bold.ttf"), size)
        rows = []
        for part in text.split("\n"):
            row = ""
            for word in part.split():
                if row and d.textlength(f"{row} {word}", font=font) > 760:
                    rows.append(row)
                    row = word
                else:
                    row = f"{row} {word}".strip()
            rows.append(row)
        step = int(size * 1.2)
        w = max(d.textlength(r, font=font) for r in rows)
        cx = 500  # a bit left of centre: the right edge is covered by the app buttons
        d.rounded_rectangle((cx - w / 2 - 40, y - 30, cx + w / 2 + 40, y + step * len(rows) + 28), 18, fill=b["colors"]["box"])
        for i, r in enumerate(rows):
            d.text((cx, y + i * step), r, font=font, fill=b["colors"]["text"], anchor="ma")
    im.save(out)


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def level(a, n=480):
    k = len(a) // n
    return np.sqrt((a[: k * n].reshape(k, n) ** 2).mean(1) + 1e-12)


def shorten_pauses(a, longest):
    quiet, out, i = level(a) < 0.006, [], 0
    while i < len(quiet):
        j = i
        while j < len(quiet) and quiet[j] == quiet[i]:
            j += 1
        if quiet[i] and (j - i) > longest * 100:
            half = int(longest * 50)
            out += [a[i * 480:(i + half) * 480], a[(j - half) * 480:j * 480]]
        else:
            out.append(a[i * 480:j * 480])
        i = j
    out.append(a[len(quiet) * 480:])
    return np.concatenate(out)


def speed_up(a, f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                          f"atempo={f:.4f}", "-f", "f32le", "-"], input=a.tobytes(), check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def split_lines(audio, meta, texts):
    """Cut one take into its lines, halfway through the pause between them, with the timestamps from the API."""
    al, cuts, pos = meta["alignment"], [0.0], 0
    if len(al["characters"]) != len(" ".join(texts)):
        sys.exit("The timestamps do not match the script. Generate this voice again.")
    for t in texts[:-1]:
        pos += len(t)
        cuts.append((al["character_end_times_seconds"][pos - 1] + al["character_start_times_seconds"][pos + 1]) / 2)
        pos += 1
    cuts.append(len(audio) / SR)
    return [audio[int(s * SR):int(e * SR)] for s, e in zip(cuts, cuts[1:])]


def loudness(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-vn", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(err.split("I:")[-1].split("LUFS")[0])


def narration(project, ad, v, lengths, b):
    """Returns (track, scene lengths). Scene lengths can grow."""
    mp3, meta = voice_file(project, ad, v)
    if not mp3.exists():
        sys.exit(f"Missing {mp3}. Run voice.py first.")
    m = json.loads(meta.read_text())
    if m["stamp"] != fingerprint(" ".join(lines(v)), v, b):
        sys.exit(f"{mp3} was made with another script or voice. Run voice.py again.")
    audio = decode(mp3)
    if isinstance(v["script"], list):
        pieces, k, start, lengths = split_lines(audio, m, lines(v)), 0, 0.0, list(lengths)
        placed = []
        for i, line in enumerate(v["script"]):
            if line:
                lengths[i] = max(lengths[i], LEAD + len(pieces[k]) / SR + (TAIL if i == len(lengths) - 1 else 0))
                placed.append((start + LEAD, pieces[k]))
                k += 1
            lengths[i] = round(lengths[i] * FPS + 0.499) / FPS
            start += lengths[i]
    else:
        room = sum(lengths) - LEAD - TAIL
        for longest in (9, 0.6, 0.45, 0.35):
            cut = shorten_pauses(audio, longest)
            if len(cut) / SR <= room:
                break
        f = len(cut) / SR / room
        if f > MAX_SPEED:
            sys.exit(f"Ad {ad['id']}-{v['key']}: the script is {len(cut) / SR:.1f}s and there is room for {room:.1f}s. "
                     "Shorten the script or make a scene longer.")
        placed = [(LEAD, speed_up(cut, f) if f > 1.005 else cut)]
    track = np.zeros(int(sum(lengths) * SR), np.float32)
    for s, x in placed:
        x, i = x[: len(track) - int(s * SR)].copy(), int(s * SR)
        n = min(480, len(x) // 4)
        x[:n] *= np.linspace(0, 1, n)
        x[-n:] *= np.linspace(1, 0, n)
        track[i:i + len(x)] += x
    return track, lengths


def render(project, ad, v, out, b, tmp):
    lengths = [s["seconds"] for s in ad["scenes"]]
    track = None
    if v:
        track, lengths = narration(project, ad, v, lengths, b)
    parts = []
    for i, (s, sec) in enumerate(zip(ad["scenes"], lengths)):
        clip = Path(project) / "footage" / s["clip"]
        if not clip.exists():
            sys.exit(f"Ad {ad['id']}: {clip} does not exist")
        speed, png, part = s.get("speed", 1), tmp / f"{i}.png", tmp / f"{i}.mp4"
        left = duration(clip) - s.get("from", 0)
        if left < sec * speed - 0.05:
            print(f"  note: ad {ad['id']} scene {i + 1} needs {sec * speed:.1f}s and the clip has {left:.1f}s, the last frame is held")
        caption(s.get("caption", ""), b, png, s.get("y", 330), s.get("size", 72))
        ffmpeg("-ss", s.get("from", 0), "-t", sec * speed, "-i", clip, "-i", png, "-filter_complex",
               f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setpts=(PTS-STARTPTS)/{speed},"
               f"fps={FPS},tpad=stop_mode=clone:stop_duration=60[a];[a][1:v]overlay=0:0,format=yuv420p,setsar=1[v]",
               "-map", "[v]", "-an", "-t", sec, "-c:v", "libx264", "-crf", "18", "-preset", "fast", part)
        parts.append(part)
    (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    silent = tmp / "silent.mp4"
    ffmpeg("-f", "concat", "-safe", "0", "-i", tmp / "list.txt", "-c", "copy", silent)
    out.parent.mkdir(exist_ok=True)
    if track is None:
        ffmpeg("-i", silent, "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac",
               "-movflags", "+faststart", out)
        return
    raw = tmp / "voice.f32"
    track.tofile(raw)
    wav = tmp / "voice.wav"
    ffmpeg("-f", "f32le", "-ar", SR, "-ac", 1, "-i", raw, wav)
    ffmpeg("-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af",
           f"volume={-16 - loudness(wav)}dB,alimiter=limit=0.8:level=0,aformat=channel_layouts=stereo",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("project")
    p.add_argument("--only")
    a = p.parse_args()
    b = brand(a.project)
    for ad in selected(ads(a.project), a.only):
        for v, out in outputs(a.project, ad):
            with tempfile.TemporaryDirectory() as t:
                render(a.project, ad, v, out, b, Path(t))
            print(f"{out}  {duration(out):.1f}s")


if __name__ == "__main__":
    main()
