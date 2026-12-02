# Post-Quantum Blockchains demo: how it was made

[Watch the 30-second MP4 with sound](https://github.com/Balance0014/source-to-explainer-video/releases/download/showcase-media/pq-tracker-demo-preview.mp4) · [direction brief](direction.md) · [facts](facts.json) · [extracted source](source.json) · [editable scene](scene.html) · [soundtrack](music.py) · [frames](contact.jpg)

This is the demo at the top of the repository README. Claude Code made it on December 2, 2026 by following `SKILL.md` step by step with this repository's scripts, the same files the `skill-only` branch installs. The input was the README of [Post-Quantum Blockchains](https://github.com/Balance0014/post-quantum-blockchains), a source-checked map of post-quantum cryptography in blockchains by the same author, pinned to commit `5be0bdf`, the tracker's December 2 website update. The tracker's website, [balance0014.github.io/post-quantum-blockchains](https://balance0014.github.io/post-quantum-blockchains/), is live, so the film ends on its address.

The prompt on screen is the request in short form: *Make a 30-second explainer video from github.com/Balance0014/post-quantum-blockchains.*

## What the agent did

| Step | Command or file | Result |
| --- | --- | --- |
| Read the source | `python scripts/ingest.py https://github.com/Balance0014/post-quantum-blockchains/blob/5be0bdfc093ecb448dfc24245938994aff986cd3/README.md --out source.json` | README pinned to commit `5be0bdf`, retrieved 2026-12-02 03:22 UTC |
| Quote the facts | [`facts.json`](facts.json) | 30 facts, each with an exact README excerpt and the commit-pinned locator |
| Count the tiles | `python examples/post-quantum-tracker/tiles.py --tracker <checkout at 5be0bdf> --icons examples/post-quantum-tracker/icons` | One tile per chain from the tracker's own `scripts/build_site.py`, the same counts as its home page; 62 chain icons copied with their sources |
| Choose the direction | [`direction.md`](direction.md) | Three concepts compared; a short evidence gate followed by the README's own counts as tiles was chosen over a countdown clock (implies a forecast) and a safety meter (implies a security verdict) |
| Build and preview | [`scene.html`](scene.html), `python scripts/preview_browser.py …` | 1920×1080 browser-canvas scene, checked frame by frame before the full render |
| Sound | `python examples/post-quantum-tracker/music.py --out audio.wav` | Original 128 BPM electronic track; the cuts sit on its bars |
| Render | `python scripts/render_browser.py --scene scene.html --facts facts.json --audio audio.wav --out pq-tracker-demo.mp4` | 720 frames, 30 s at 24 fps, rendered in 10.3 seconds on an Apple M5 Pro Mac |
| Check | `python scripts/verify.py --video pq-tracker-demo.mp4 --facts facts.json --source-json source.json --contact-sheet contact.jpg` | `{"facts_checked": 30, "video": {"duration": 30.0, "width": 1920, "height": 1080, "fps": 24.0, "audio": true}, …}` |

The README GIF is the same film at 960 px and 8 fps (under 5 MB); watch the MP4 for full quality and sound.

## Reproduce it

From the repository root, with the browser requirements installed:

```bash
python3 examples/post-quantum-tracker/music.py --out /tmp/pq-tracker-audio.wav
python3 scripts/render_browser.py --scene examples/post-quantum-tracker/scene.html --facts examples/post-quantum-tracker/facts.json --audio /tmp/pq-tracker-audio.wav --out /tmp/pq-tracker-demo.mp4
python3 scripts/verify.py --video /tmp/pq-tracker-demo.mp4 --facts examples/post-quantum-tracker/facts.json --source-json examples/post-quantum-tracker/source.json --contact-sheet /tmp/pq-tracker-contact.jpg
```

The monospace text uses the system's Menlo or another local monospace font, so letter widths can differ slightly on Linux.

## What is real and what is illustrative

- Every tracker word and number on screen is a `display` value in `facts.json`, and each one quotes the README at commit `5be0bdf`.
- The README lines in the first act are verbatim excerpts; `…` marks omitted text.
- The claim cards and the rows in `data/chains.json` are placeholders. They carry the README's real source types and statuses, but no chain's real claim.
- The tiles use the three counts at the top of the README, data as of November 27, 2026: of the 43 largest blockchains (CoinGecko top 100 with their own network), 3 let holders use a post-quantum signature on mainnet today (NEAR Protocol, Bittensor and Algorand); of all 68 chains tracked, 26 offer post-quantum signatures on mainnet (19 by default, 7 opt-in); 34 of the 68 had an official account or a core figure post about their quantum plans on X in the last 90 days (63 original posts, each checked).
- Each tile is one real chain: the 43 largest in CoinGecko rank order, then the other 25 A–Z on a fresh row. Which tiles light comes from the tracker's data at the same commit, counted by [`tiles.py`](tiles.py) with the tracker's own `scripts/build_site.py`: 3 of the 43 and 26 of the 68 by `headline`, in the website's stage colours (by default, opt-in), and for the posts on X every tile first goes dark, then the 34 chains counted by `x_stats` light up (20 of the 43, 14 of the others), with 63 post bubbles. Only the three chips carry names, because the README names only those three. No real post or account is shown.
- Each tile shows the chain's own icon, grey until its chain lights up, as the tracker website shows it: on a white plate. The tracker has an icon for 62 of the 68 chains and shows none for the other 6; the film prints their ticker instead. The site mark (six steps, one per stage) is drawn from its definition in the tracker's `scripts/build_site.py`.
- `scene.html` checks itself: it throws an error, so the render stops, if any lit-tile count, chain total, bubble count or name chip differs from the quoted caption (3, 43, 26, 68, 19, 7, 34, 63), or if an icon the tracker has didn't load. The rendered MP4 was also counted from its pixels: 3, 26 (19 by default + 7 opt-in) and 34 lit tiles on the same chains as the data, and 63 bubbles.
- The film says nothing about whether any chain is safe, and nothing about prices; the README's own limit is on screen: not a security ranking or a price signal.
- The text about the skill itself (the four steps, `output.mp4`, the `verify.py` result) describes this production run.

## Soundtrack

[`music.py`](music.py) synthesises the whole track with NumPy: kick, clap, hats, bass, supersaw chords, an arpeggio, risers and impacts, at 128 BPM in A minor. No samples, loops or third-party audio are used, so the track is original and covered by this repository's MIT licence. At 128 BPM one bar is 1.875 s and 16 bars are exactly 30 s; the scene's cuts sit on those bars, with the drop on the first tiles.

## Chain icons

[`icons/`](icons) holds each chain's own icon, copied from the tracker at the same commit by `tiles.py`. [`icons/SOURCES.json`](icons/SOURCES.json) records the exact file each one was copied from (the project's own GitHub organization avatar, or a logo file the project publishes), as the tracker's `data/icons.json` does. Each icon is its project's mark and its copyright stays with the project; the icons are not covered by this repository's MIT licence.
