#!/usr/bin/env python3
"""Build the page where the team watches, votes and comments, and add up what they say.

    python review.py PROJECT                         # writes PROJECT/review/index.html and light videos
    python review.py PROJECT --merge a.json b.json   # one table with everybody's opinions
"""
import argparse, json
from pathlib import Path
from common import ads, brand, ffmpeg, outputs

HERE = Path(__file__).parent


def build(project):
    b, out, data = brand(project), Path(project) / "review", []
    (out / "v").mkdir(parents=True, exist_ok=True)
    for ad in ads(project):
        vs = []
        for v, src in outputs(project, ad):
            if not src.exists():
                continue
            light = out / "v" / src.name
            if not light.exists() or light.stat().st_mtime < src.stat().st_mtime:
                ffmpeg("-i", src, "-vf", "scale=540:-2", "-c:v", "libx264", "-crf", 28, "-preset", "fast", "-c:a", "aac",
                       "-b:a", "96k", "-movflags", "+faststart", light)
                ffmpeg("-ss", 1, "-i", src, "-frames:v", 1, "-vf", "scale=400:-2", "-q:v", 6, light.with_suffix(".jpg"))
            vs.append({"key": v["key"] if v else "only", "label": v.get("label", v["voice"]) if v else "", "file": src.stem})
        if vs:
            data.append({"id": ad["id"], "title": ad["title"], "versions": vs})
    page = (HERE / "review_template.html").read_text(encoding="utf-8")
    safe = json.dumps({"brand": b["name"], "ads": data}, ensure_ascii=False).replace("<", "\\u003c")
    (out / "index.html").write_text(page.replace("__DATA__", safe), encoding="utf-8")
    print(f"{len(data)} ads in {out / 'index.html'}")


def merge(project, files):
    people = [json.loads(Path(f).read_text(encoding="utf-8")) for f in files]
    rows = []
    for ad in ads(project):
        op = [(p["name"], p["opinions"].get(ad["id"], {})) for p in people]
        votes = {}
        for _, o in op:
            for k in o.get("favourites", []):
                votes[k] = votes.get(k, 0) + 1
        out = [n for n, o in op if o.get("discard")]
        notes = [f"{n}: {o['comment']}" for n, o in op if o.get("comment")]
        rows.append((sum(bool(o.get("favourites")) for _, o in op), ad, votes, out, notes))
    text = ["| Ad | People who like it | Votes by version | Discard | Comments |", "|---|---|---|---|---|"]
    clean = lambda s: str(s).replace("|", "/").replace("\n", " ")
    for n, ad, votes, out, notes in sorted(rows, key=lambda r: -r[0]):
        text.append("| " + " | ".join(map(clean, [f"{ad['id']} {ad['title']}", n, ", ".join(f"{k}: {x}" for k, x in votes.items()),
                                                    ", ".join(out), "; ".join(notes)])) + " |")
    path = Path(project) / "opinions.md"
    path.write_text("\n".join(text) + "\n", encoding="utf-8")
    print("\n".join(text), f"\n\nSaved in {path}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("project")
    p.add_argument("--merge", nargs="+", metavar="JSON")
    a = p.parse_args()
    merge(a.project, a.merge) if a.merge else build(a.project)
