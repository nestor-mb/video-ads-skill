#!/usr/bin/env python3
"""Generate the narration for each ad version with the ElevenLabs API.

    python voice.py PROJECT                  # only estimates credits, spends nothing
    python voice.py PROJECT --yes            # generates what is missing
    python voice.py PROJECT --only 01,02 --yes

Needs ELEVENLABS_API_KEY in the environment for --yes. Never put the key in a file of the project.
Audio is cached by text + voice + settings, so running it again does not charge twice.
"""
import argparse, base64, json, os, sys, urllib.error, urllib.request
from common import ads, brand, fingerprint, lines, selected, voice_file

API = "https://api.elevenlabs.io/v1/text-to-speech/{}/with-timestamps?output_format=mp3_44100_128"


def generate(text, voice_id, b):
    body = {"text": text, "model_id": b.get("model_id", "eleven_v4"),
            "voice_settings": b.get("voice_settings", {"stability": 0.5, "similarity_boost": 0.75})}
    if b.get("language_code"):
        body["language_code"] = b["language_code"]
    req = urllib.request.Request(API.format(voice_id), json.dumps(body).encode(), {
        "xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("project")
    p.add_argument("--only", help="comma separated ad ids")
    p.add_argument("--yes", action="store_true", help="spend the credits")
    a = p.parse_args()
    b = brand(a.project)
    todo, total = [], 0
    for ad in selected(ads(a.project), a.only):
        for v in ad.get("versions", []):
            text = " ".join(lines(v))
            if v["voice"] not in b["voices"]:
                sys.exit(f"Ad {ad['id']}: voice '{v['voice']}' is not in brand.json")
            mp3, meta = voice_file(a.project, ad, v)
            stamp = fingerprint(text, v, b)
            if mp3.exists() and meta.exists() and json.loads(meta.read_text())["stamp"] == stamp:
                continue
            todo.append((ad, v, text, mp3, meta, stamp))
            total += len(text)
            print(f"{ad['id']}-{v['key']}  {v['voice']:<12} {len(text):>5} characters")
    print(f"{len(todo)} files to generate, about {total} credits (1 per character on Eleven v4; check your plan)")
    if not a.yes or not todo:
        return
    if not os.environ.get("ELEVENLABS_API_KEY"):
        sys.exit("Set ELEVENLABS_API_KEY first")
    for ad, v, text, mp3, meta, stamp in todo:
        try:
            r = generate(text, b["voices"][v["voice"]]["id"], b)
        except urllib.error.HTTPError as e:
            sys.exit(f"{ad['id']}-{v['key']}: ElevenLabs answered {e.code}: {e.read().decode(errors='replace')[:400]}")
        mp3.parent.mkdir(exist_ok=True)
        mp3.write_bytes(base64.b64decode(r["audio_base64"]))
        meta.write_text(json.dumps({"stamp": stamp, "credits": len(text), "alignment": r["alignment"]}))
        print("ok", mp3)


if __name__ == "__main__":
    main()
