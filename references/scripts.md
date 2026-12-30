# Writing scripts

- Open with something to see or to answer. Leave the brand for later.
- One idea per ad.
- Write for the ear: short sentences, everyday words, numbers in words.
- What is said must match what is on screen at that moment. We discarded several ads because it did not.
- A story usually needs fewer words than you think. Start with about 13 characters for each second of video.
- Captions can be shorter than the voice. They must make sense with the sound off.
- Use only claims from `facts` in `brand.json`.

## Two ways to write a script in `ads.json`

**A text** is one continuous narration over the whole video:

```json
{"key": "a", "voice": "warm", "script": "This jar is about to go on a trip. We closed it by hand..."}
```

**A list** has one line per scene. Each scene waits for its line to finish. Use `""` for a silent scene:

```json
{"key": "b", "voice": "warm", "script": ["We close every jar by hand.", "", "Straight to your home."]}
```

The voice is generated in one take, so the tone stays the same, and cut with the timestamps that ElevenLabs returns.

## Scene fields

`clip`, `seconds` and optionally `from` (second where it starts), `speed`, `caption`, `y` (height of the caption, 330 by default) and `size`.
