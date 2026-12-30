#!/usr/bin/env python3
"""Share the tokens, credits and money of a batch between its ads.

    python costs.py usage.json > costs.csv

usage.json:
  currency, usd_rate        currency to show and how much of it one dollar buys
  credits_used              total from your ElevenLabs account, auditions and retakes included
  credits_usd               what those credits cost you
  stages                    [{name, tokens, usd, split, ads}] split = "equal" or "characters"
  ads                       [{id, title, kept, characters}] characters = everything narrated for that ad, all versions
"""
import csv, json, sys


def main(path):
    u = json.load(open(path, encoding="utf-8"))
    rows = {a["id"]: dict(a, tokens=0.0, ai=0.0) for a in u["ads"]}
    chars = sum(a["characters"] for a in u["ads"])
    for s in u["stages"]:
        ids = list(rows) if s["ads"] == "all" else s["ads"]
        weight = {i: rows[i]["characters"] if s["split"] == "characters" else 1 for i in ids}
        for i in ids:
            part = weight[i] / sum(weight.values())
            rows[i]["tokens"] += s["tokens"] * part
            rows[i]["ai"] += s["usd"] * part
    cur, rate = u["currency"], u["usd_rate"]
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["ad", "title", "kept", "tokens", "credits", f"claude_{cur}", f"elevenlabs_{cur}", f"total_{cur}"])
    total = [0, 0, 0, 0]
    for r in rows.values():
        share = r["characters"] / chars if chars else 0
        vals = [r["tokens"], u["credits_used"] * share, r["ai"] * rate, u["credits_usd"] * share * rate]
        total = [t + v for t, v in zip(total, vals)]
        w.writerow([r["id"], r["title"], "yes" if r["kept"] else "no", round(vals[0]), round(vals[1]),
                    f"{vals[2]:.2f}", f"{vals[3]:.2f}", f"{vals[2] + vals[3]:.2f}"])
    w.writerow(["TOTAL", "", sum(bool(r["kept"]) for r in rows.values()), round(total[0]), round(total[1]),
                f"{total[2]:.2f}", f"{total[3]:.2f}", f"{total[2] + total[3]:.2f}"])


if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
