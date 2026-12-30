# Video ads with Claude Code and ElevenLabs, from your own footage

[Léelo en español](README.es.md)

![97 video ads in eight days, at €0.84 each, made with a Claude Code skill and ElevenLabs voices](docs/cover.png)

You probably have a phone full of clips and one ad that works. This **Claude Code skill** turns them into a batch of short vertical video ads for Meta, Instagram Reels and TikTok, with **ElevenLabs voiceovers** and a page where your team votes on every version.

I built it from a real project. In eight days I made 97 different ads for [my family's honey shop](https://dulcimelis.com/) without filming anything new or opening a video editor. I kept 77.

**[Install it](#install)** · **[See what each ad cost](examples/dulcimelis/COSTS.md)** · **[See how we did it](examples/dulcimelis/README.md)**

## Four ads made with this process

![Four short video ads for a honey shop: a jar that tells its own story, "Don't buy our honey if you're in a hurry", from flower to jar, and a true or false quiz](docs/video-ads-examples.gif)

A jar that tells its own story. "Don't buy our honey if you're in a hurry". The journey from flower to jar. A true or false quiz. They come from the same shop and much of the same footage, and none of them looks like the others.

## Why use it

- **Your product is real, so your ads are too.** It works with your clips. It doesn't create avatars, actors or places with AI.
- **It starts from what already sells.** First come new openings for your best ad, then new formats.
- **You hear the voice before you pay for all of them.** It tries scripts and voices on one ad and shows you the credits before spending any.
- **Feedback doesn't get lost in a chat.** Your team watches, votes and comments on one page, and Claude uses it for the next round.
- **You know what each ad cost.** Tokens, credits and money, one by one.

## How it works

![Five steps: your clips, scripts, voices, editing and review, with the comments going into the next round](docs/how-it-works.png)

You start with five ads, not a hundred. The skill stops and asks you before it uses a claim, chooses a voice, spends credits, discards an ad or publishes anything.

## A page to review video ads with your team

![Review page with three video ads, buttons to switch between voices, hearts to mark favourites, a discard button and a comment box](docs/review-page.jpg)

If you only take one thing from here, take this page. Everyone can compare voices on the same video, mark favourites and say what they would change. It works on a phone and needs no account.

*The page the skill builds, with three of our ads and sample comments.*

## What it cost to make 97 video ads

| | Used | Value |
|---|---|---|
| Claude (Opus 5.6) | 101.7 million tokens | €76.02 |
| ElevenLabs (Eleven v4) | 28,579 credits | €5.61 |
| **Total** | | **€81.63** |
| **Per ad** | | **€0.84** |

The totals are measured and the split between ads is an estimate. The Claude figure is what the tokens would cost at API prices. It doesn't include my time, the footage we already had or ad spend. [Here is the method](examples/dulcimelis/COSTS.md) and [the cost of each ad](examples/dulcimelis/costs.csv).

## Install

You need [Claude Code](https://code.claude.com/docs), Python 3.9 or later, ffmpeg and an [ElevenLabs](https://elevenlabs.io/) account with an API key.

```bash
git clone https://github.com/nestor-mb/video-ads-skill ~/.claude/skills/video-ads
pip install -r ~/.claude/skills/video-ads/requirements.txt
export ELEVENLABS_API_KEY=...   # in your terminal, never in the chat or in a project file
```

Open Claude Code in the folder with your clips and ask:

```text
Use the video-ads skill. I sell handmade soap at example.com and my clips are in this folder.
Our best ad so far is winner.mp4. Start with five ads.
```

<details>
<summary><b>Use the scripts without Claude</b></summary>

Copy `examples/starter`, put your clips in a `footage/` folder and edit the two JSON files.

| Command | What it does |
|---|---|
| `python scripts/voice.py PROJECT` | Estimates the credits. Add `--yes` to generate the voices |
| `python scripts/render.py PROJECT` | Edits the videos into `out/` |
| `python scripts/review.py PROJECT` | Builds the review page |
| `python scripts/review.py PROJECT --merge a.json b.json` | Puts everybody's opinions in one table |
| `python scripts/costs.py usage.json` | Shares tokens, credits and money between the ads |

</details>

## Questions

### Can Claude make video ads?

Claude writes the scripts and the code that edits your clips. ElevenLabs creates the voices, and ffmpeg puts the video together. You bring the footage and decide what is good.

### Does it generate UGC videos or AI avatars?

No. It edits what you have filmed. If you're short of footage, it tells you what to record.

### Which businesses is it for?

Online shops and small brands that can show a product, a process or an order being packed. We used it for honey. It should suit soap, ceramics, coffee or clothes just as well, though we haven't tried them.

### Which languages can the voiceovers use?

Any language that the ElevenLabs model you choose supports. Our ads are in Spanish.

### Will the ads sell?

Nobody can promise that. Publish a few for free, compare them and pay only for the ones that do well. The skill includes [that plan](references/plan.md).

## Status

This is the first version. I've tried the editing and the review page with test clips and simulated audio, but not the full process with real calls to ElevenLabs from this repo. If something fails, [open an issue](https://github.com/nestor-mb/video-ads-skill/issues).

## Who made it

I'm [Néstor Montilla](https://nestormontilla.com/), a growth manager, and I've run the Dulcimelis online shop since 2016. I made this with Claude. You may also like [the first 72 hours of CRO](https://github.com/nestor-mb/the-first-72-hours-of-cro), my study of 43 A/B tests from ASOS.

If it helps you make your first five ads, leave a star so others can find it.

The code has an [MIT licence](LICENSE). The Dulcimelis images, videos and brand aren't included in it.
