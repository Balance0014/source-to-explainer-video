# Post-Quantum Blockchains demo: how it was made

[Watch the 30-second MP4 with sound](https://github.com/Balance0014/source-to-explainer-video/releases/download/showcase-media/pq-tracker-demo-preview.mp4) · [direction brief](direction.md) · [facts](facts.json) · [extracted source](source.json) · [editable scene](scene.html) · [frames](contact.jpg)

This is the demo at the top of the repository README. It was made on November 28, 2026 by Claude Code with this skill installed from the public `skill-only` branch, following `SKILL.md` step by step. The input was the README of [Post-Quantum Blockchains](https://github.com/Balance0014/post-quantum-blockchains), a source-checked map of post-quantum cryptography in blockchains by the same author, taken from its `pages-tracker` branch and pinned to commit `c683fb2`.

The prompt on screen is the request in short form: *Make a 30-second explainer video from github.com/Balance0014/post-quantum-blockchains.*

## What the agent did

| Step | Command or file | Result |
| --- | --- | --- |
| Read the source | `python scripts/ingest.py https://github.com/Balance0014/post-quantum-blockchains/blob/c683fb2b0abf0a439daa9dbf81f980ca295ea5f7/README.md --out source.json` | README pinned to commit `c683fb2`, retrieved 2026-11-28 08:03 UTC |
| Quote the facts | [`facts.json`](facts.json) | 29 facts, each with an exact README excerpt and the commit-pinned locator |
| Choose the direction | [`direction.md`](direction.md) | Three concepts compared; a short evidence gate followed by the README's own counts as tiles was chosen over a countdown clock (implies a forecast) and a safety meter (implies a security verdict) |
| Build and preview | [`scene.html`](scene.html), `python scripts/preview_browser.py …` | 1920×1080 browser-canvas scene, checked frame by frame before the full render |
| Sound | `python scripts/sound.py --duration 30 --bpm 104 --cue 1.75 --cue 6 --cue 9.75 --cue 11.08 --cue 13.18 --cue 14.95 --cue 17.8 --cue 20.5 --cue 23.6 --cue 26.9 --out audio.wav` | Original procedural bed, cues on the beats |
| Render | `python scripts/render_browser.py --scene scene.html --facts facts.json --audio audio.wav --out pq-tracker-demo.mp4` | 720 frames, 30 s at 24 fps, rendered in 13.14 seconds on an Apple M5 Pro Mac |
| Check | `python scripts/verify.py --video pq-tracker-demo.mp4 --facts facts.json --source-json source.json --contact-sheet contact.jpg` | `{"facts_checked": 29, "video": {"duration": 30.0, "width": 1920, "height": 1080, "fps": 24.0, "audio": true}, …}` |

The README GIF is the same film at 960 px and 8 fps (under 5 MB); watch the MP4 for full quality and sound.

## Reproduce it

From the repository root, with the browser requirements installed:

```bash
curl -L -o examples/post-quantum-tracker/audio.wav https://github.com/Balance0014/source-to-explainer-video/releases/download/showcase-media/pq-tracker-demo-audio.wav
python3 scripts/render_browser.py --scene examples/post-quantum-tracker/scene.html --facts examples/post-quantum-tracker/facts.json --audio examples/post-quantum-tracker/audio.wav --out /tmp/pq-tracker-demo.mp4
python3 scripts/verify.py --video /tmp/pq-tracker-demo.mp4 --facts examples/post-quantum-tracker/facts.json --source-json examples/post-quantum-tracker/source.json --contact-sheet /tmp/pq-tracker-contact.jpg
```

The monospace text uses the system's Menlo or another local monospace font, so letter widths can differ slightly on Linux.

## What is real and what is illustrative

- Every tracker word and number on screen is a `display` value in `facts.json`, and each one quotes the README at commit `c683fb2`.
- The README lines in the first act are verbatim excerpts; `…` marks omitted text.
- The claim cards and the rows in `data/chains.json` are placeholders. They carry the README's real source types and statuses, but no chain's real claim.
- The tiles use the three counts at the top of the README, data as of November 27, 2026: of the 43 largest blockchains (CoinGecko top 100 with their own network), 3 let holders use a post-quantum signature on mainnet today (NEAR Protocol, Bittensor and Algorand); of all 67 chains tracked, 26 offer post-quantum signatures on mainnet (19 by default, 7 opt-in); 34 of the 67 had an official account or a core figure post about their quantum plans on X in the last 90 days (61 original posts, each checked).
- Each tile is one real chain: the 43 largest in CoinGecko rank order, then the other 24 A–Z on a fresh row. Which tiles light comes from `data/chains.json` at the same commit, counted with the tracker's own `scripts/build_site.py`: 3 of the 43 and 26 of the 67 by `headline`, and for the posts on X every tile first goes dark, then the 34 chains counted by `x_stats` light up (20 of the 43, 14 of the others), with 61 post bubbles. Tiles carry no names; only the three chips are named, because the README names only those three. No real post or account is shown.
- `scene.html` checks itself: it throws an error, so the render stops, if any lit-tile count, chain total or bubble count differs from the number in the quoted caption (3, 43, 26, 67, 19, 7, 34, 61).
- The film says nothing about whether any chain is safe, and nothing about prices; the README's own limit is on screen: not a security ranking or a price signal.
- The tracker's website isn't shown or linked; the repository is.
- The text about the skill itself (the four steps, `output.mp4`, the `verify.py` result) describes this production run.
