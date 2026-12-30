"""Shared helpers. A project is a folder with brand.json, ads.json and footage/."""
import hashlib, json, re, subprocess, sys
from pathlib import Path


def brand(project):
    return json.loads((Path(project) / "brand.json").read_text(encoding="utf-8"))


def ads(project):
    data = json.loads((Path(project) / "ads.json").read_text(encoding="utf-8"))
    seen = set()
    for ad in data:
        if not re.fullmatch(r"[A-Za-z0-9_]+", ad["id"]) or ad["id"] in seen:
            sys.exit(f"Ad id '{ad['id']}' is repeated or has characters other than letters, digits and _")
        seen.add(ad["id"])
        keys = [v["key"] for v in ad.get("versions", [])]
        if len(set(keys)) != len(keys) or not all(re.fullmatch(r"[A-Za-z0-9_]+", k) for k in keys):
            sys.exit(f"Ad {ad['id']}: version keys must be unique and use only letters, digits and _")
        for v in ad.get("versions", []):
            if isinstance(v["script"], list) and len(v["script"]) != len(ad["scenes"]):
                sys.exit(f"Ad {ad['id']}-{v['key']}: a script written as a list needs one line per scene ('' for silence)")
    return data


def selected(items, only):
    ids = set(only.split(",")) if only else None
    missing = (ids or set()) - {x["id"] for x in items}
    if missing:
        sys.exit(f"Unknown ads: {', '.join(sorted(missing))}")
    return [x for x in items if not ids or x["id"] in ids]


def lines(version):
    s = version["script"]
    return [x for x in s if x] if isinstance(s, list) else [s]


def fingerprint(text, version, b):
    return hashlib.sha256(json.dumps([text, b["voices"][version["voice"]]["id"], b.get("model_id"),
                                      b.get("voice_settings"), b.get("language_code")]).encode()).hexdigest()


def voice_file(project, ad, version):
    base = Path(project) / "voice" / f"{ad['id']}-{version['key']}"
    return base.with_suffix(".mp3"), base.with_suffix(".json")


def outputs(project, ad):
    """[(version or None, path of the finished video)]"""
    out = Path(project) / "out"
    vs = ad.get("versions", [])
    return [(v, out / f"{ad['id']}-{v['key']}.mp4") for v in vs] or [(None, out / f"{ad['id']}.mp4")]


def ffmpeg(*args, **kw):
    return subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True, **kw)


def duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(path)], check=True, capture_output=True, text=True).stdout)
