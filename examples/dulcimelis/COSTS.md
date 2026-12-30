# What 97 ads cost

**About €82, or €0.84 per ad.** Counting only the 77 I kept, €1.06 each.

| | Used | Value |
|---|---|---|
| Claude (Opus 5.6) | 101.7 million tokens | €76.02 ($81.26) |
| ElevenLabs (Eleven v4) | 28,579 credits | €5.61 ($6) |
| **Total** | | **€81.63** |

I didn't pay the €76 separately, because I used Claude within my subscription. It is what the same tokens would cost at API list prices. The $6 is the list price of a month of the ElevenLabs Starter plan, before tax, counted in full even though I had credits left.

It doesn't include my time, the footage we already had, or ad spend. These videos hadn't had any yet.

## Where the tokens went

| | Tokens |
|---|---|
| Context read again from cache | 93.4 million |
| Context written to cache | 6.2 million |
| New input | 1.4 million |
| Output: scripts, code and replies | 0.7 million |

Most of it is Claude reading the conversation again at each step, which is much cheaper than new text.

## By type of ad

| | Ads | Average tokens | Average credits | Average cost |
|---|---|---|---|---|
| No ElevenLabs voice | 30 | 0.75 million | 0 | €0.57 |
| With ElevenLabs voice, one or more versions | 67 | 1.18 million | 427 | €0.96 |
| **All** | **97** | **1.05 million** | **295** | **€0.84** |

The most expensive was number 20, where we tried the voices, at €2.14.

[The table with the 97 ads](costs.csv) has the tokens, credits and euros of each one.

## How it is calculated

- **Measured:** total tokens and their cost, from the usage record of the two work sessions where the ads were made. It includes research, scripts, code, documents, the review page and dead ends. It doesn't include writing the post or this skill.
- **Measured:** total credits, from the ElevenLabs account.
- **Estimated:** the cost of each ad. Nobody records tokens per video, so we shared them out. The first 79 videos split their session equally. The 18 later ones are counted at the same rate, and the rest of the second session, which was mostly voices and review, is shared by the number of characters narrated.
- **Estimated:** credits per ad. The scripts of the 67 narrated ads add up to 24,439 characters. The other 4,140 credits, from auditions, retakes and generations we couldn't trace, are shared in the same proportion.
- **Exchange rate:** $1 = €0.9356, [28 December 2026](https://www.infobae.com/espana/2026/12/28/cuantos-euros-me-dan-por-un-dolar-este-28-de-diciembre/).
- **Prices:** Claude Opus 5.6 per million tokens: $4 input, $8 cache write, $0.20 cache read and $20 output. [ElevenLabs plans](https://elevenlabs.io/pricing). Both checked in December 2026.

Repeat it with your own numbers: `python scripts/costs.py examples/dulcimelis/usage.json`
