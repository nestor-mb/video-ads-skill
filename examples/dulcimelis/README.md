# How we made 97 video ads for a honey shop

[Dulcimelis](https://dulcimelis.com/) is my family's honey business. Between 23 and 30 December 2026 we made 97 different video ads from footage we already had, plus versions with other voices and scripts.

![Six of the formats: from flower to jar, true or false, a shopping list, an animation of honey crystals, "Don't buy our honey if you're in a hurry" and a jar that tells its own story](../../docs/formats.jpg)

| Round | What we made | What I decided |
|---|---|---|
| 1 | 79 videos, starting with new openings for our best ad | Which formats to develop |
| 2 | Eight versions of one video, with four voices and two scripts | A story works better than reading the captions |
| 3 | Both scripts for the other 38 silent videos | The story in 29, the captions in 3. One voice out, four new ones to try |
| 4 | 12 new videos and new voices for some of the first ones | More science and more true or false. No candles, because we don't sell them |
| 5 | Six more: three new endings for one ad and three where a bee or a jar speaks | Four stayed |

The result was 77 videos to use, 53 of them with an ElevenLabs voice, and 20 discarded.

## The same video with two scripts

**Captions read aloud:** "We close every jar by hand. And label it by hand. A kilo of lavender, ready. Into the box. And straight to your home."

**Told as a story:** "This jar of lavender honey is about to go on a trip. At Dulcimelis we've closed it by hand, put its label on, and we're placing it in the box, carefully. And where is it going? To your home."

(Translated from Spanish.)

## The review page

Ours was in Spanish. This is the version the skill builds, with three of the same ads and sample comments.

![Review page with three videos, buttons to switch voices, hearts for favourites and a comment box](../../docs/review-page.jpg)

## What the skill does better than we did

- We used the ElevenLabs web app and transcribed the audio to find each word. The skill asks the API for the timestamps.
- Our two scripts were read by different voices, so part of the preference may be the voice. The skill uses the same voices for both.
- I was the only one voting in the first rounds. The skill prepares the page from the first five ads.

## Costs

See [COSTS.md](COSTS.md) for the total and [costs.csv](costs.csv) for each of the 97 ads.
