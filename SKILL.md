---
name: video-ads
description: Turn a business's own footage into a batch of short vertical video ads with ElevenLabs voices, a page where the team votes and comments, a publishing plan and a cost breakdown. Use when someone wants many video ads, new versions of a winning ad, or voiceovers for silent clips.
---

# Video ads from your own footage

You do the production. The person decides what is true, what sounds right and what gets published. Work in small rounds: five ads first, then more of what they liked.

`SKILL_DIR` is the folder of this file. Needs Python 3.9+, `pip install -r SKILL_DIR/requirements.txt`, and ffmpeg with ffprobe.

## Stop and ask

Never pass these points without a clear answer from the person:

1. **Facts.** What the ads can and can't say. Anything about health, price, origin or results needs their confirmation.
2. **Voices.** They listen and choose. You can't judge if a voice fits the brand.
3. **Credits.** Show the estimate from `voice.py` and wait for a yes before using `--yes`.
4. **People.** Clips with recognisable people need permission. Clone a voice only with its owner's written consent.
5. **Discards.** Only they decide what is out.
6. **Publishing and ad spend.** Never do either on your own.

Never ask for an API key in the chat. They set `ELEVENLABS_API_KEY` in their own environment.

## 1. Find the starting point

Ask for the best ad they have and why they think it works: purchases, spend, period. If you can read their ad account, compare ads with each other and don't treat the platform's attributed sales as exact. With no history, start from the question customers ask most.

Write down what the winner shows in its first three seconds. That is what you keep.

## 2. Go through the footage

Create the project from `SKILL_DIR/examples/starter`: `brand.json`, `ads.json` and a `footage/` folder with their clips.

Look at every clip by extracting a few frames with ffmpeg. List what each one shows, its useful seconds and its problems: other people, old prices, addresses, brands. If footage is short, say what to film before you write more scripts. Don't fill the gap with generated people or places.

Complete `brand.json` with them: colours, font, confirmed `facts` and `never_say`.

## 3. Write five different ads

Read `references/formats.md`. Choose five formats that don't look alike, at least one of them a new opening for the winner. Then read `references/scripts.md` and write them in `ads.json`.

Show the scripts as text before you generate anything.

## 4. Try voices on one ad

Take the clearest ad and write two scripts for it: one that reads the captions and one that tells a story. Use the **same voices for both**, or you won't know if they preferred the script or the voice.

```bash
python SKILL_DIR/scripts/voice.py PROJECT --only 01          # estimate, free
python SKILL_DIR/scripts/voice.py PROJECT --only 01 --yes    # after their yes
python SKILL_DIR/scripts/render.py PROJECT --only 01
```

They find voice ids in the ElevenLabs voice library. When they have chosen, do the same for the other four ads.

`render.py` stops if a story doesn't fit in its scenes. Shorten the script or give a scene more time. Don't raise the speed limit.

## 5. Check your work

Before showing anything, extract a frame from every scene and look at it. Check that captions can be read, that what is said matches what is seen, and that every claim is in `facts`. Say which videos you checked and which you didn't.

## 6. Review page

```bash
python SKILL_DIR/scripts/review.py PROJECT
```

This writes `PROJECT/review/`. It opens from the folder or from any static host. Each person votes, comments and downloads a small file with their opinions. Put the files together with:

```bash
python SKILL_DIR/scripts/review.py PROJECT --merge ana.json luis.json
```

If you can publish artifacts with shared storage, offer to keep the opinions there, so that nobody has to send files. Ask before sharing the page with anyone: it contains unpublished ads and internal comments.

## 7. Next round

Read every comment. For each discard, write the reason in `PROJECT/decisions.md` and check the next scripts against it. Make more of what got votes and don't repeat a format that was rejected. Go from five ads to ten, then to batches of 10 to 15.

## 8. Plan and costs

Read `references/plan.md` and propose a calendar. The person approves it.

For the costs, fill in a `usage.json` like `SKILL_DIR/examples/dulcimelis/usage.json` and run `costs.py`. Use measured tokens and credits where you have them. Say which figures are estimates, and keep what they really paid apart from what the tokens would cost through the API.
