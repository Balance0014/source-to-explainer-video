# MarkItDown demo: how it was made

[Watch the 30-second MP4 with sound](https://github.com/Balance0014/source-to-explainer-video/releases/download/showcase-media/markitdown-demo-preview.mp4) · [direction brief](direction.md) · [facts](facts.json) · [extracted source](source.json) · [editable scene](scene.html) · [frames](contact.jpg)

This is the demo at the top of the repository README. It was made on November 28, 2026 by Claude Code with this skill installed from the public `skill-only` branch, following `SKILL.md` step by step. The input was the public [microsoft/markitdown](https://github.com/microsoft/markitdown) repository. It is an unofficial demo and is not affiliated with Microsoft.

The prompt on screen is the request in short form: *Make a 30-second explainer video from github.com/microsoft/markitdown.*

## What the agent did

| Step | Command or file | Result |
| --- | --- | --- |
| Read the source | `python scripts/ingest.py https://github.com/microsoft/markitdown --out source.json` | README pinned to commit `ed178952`, retrieved 2026-11-28 06:59 UTC |
| Quote the facts | [`facts.json`](facts.json) | 24 facts, each with an exact README excerpt and the commit-pinned locator |
| Choose the direction | [`direction.md`](direction.md) | Two concepts compared; documents crossing a plane and coming out as Markdown was chosen over a "crusher" that would imply flattening |
| Build and preview | [`scene.html`](scene.html), `python scripts/preview_browser.py …` | 1920×1080 browser-canvas scene, checked frame by frame before the full render |
| Sound | `python scripts/sound.py --duration 30 --bpm 104 --cue 1.75 --cue 6 --cue 10.66 --cue 12.56 --cue 14.46 --cue 16.36 --cue 23.6 --cue 26.9 --out audio.wav` | Original procedural bed, cues on the beats |
| Render | `python scripts/render_browser.py --scene scene.html --facts facts.json --audio audio.wav --out markitdown-demo.mp4` | 720 frames, 30 s at 24 fps, rendered in 13 seconds on an Apple M5 Pro Mac |
| Check | `python scripts/verify.py --video markitdown-demo.mp4 --facts facts.json --source-json source.json --contact-sheet contact.jpg` | `{"facts_checked": 24, "video": {"duration": 30.0, "width": 1920, "height": 1080, "fps": 24.0, "audio": true}, …}` |

The README GIF is the same film at 928 px and 8 fps (under 5 MB); watch the MP4 for full quality and sound.

## Reproduce it

From the repository root, with the browser requirements installed:

```bash
curl -L -o examples/markitdown/audio.wav https://github.com/Balance0014/source-to-explainer-video/releases/download/showcase-media/markitdown-demo-audio.wav
python3 scripts/render_browser.py --scene examples/markitdown/scene.html --facts examples/markitdown/facts.json --audio examples/markitdown/audio.wav --out /tmp/markitdown-demo.mp4
python3 scripts/verify.py --video /tmp/markitdown-demo.mp4 --facts examples/markitdown/facts.json --source-json examples/markitdown/source.json --contact-sheet /tmp/markitdown-contact.jpg
```

The monospace text uses the system's Menlo or another local monospace font, so letter widths can differ slightly on Linux.

## What is real and what is illustrative

- Every MarkItDown word on screen is a `display` value in `facts.json`, and each one quotes the README at commit `ed178952`.
- The README lines in the first act are verbatim excerpts; `…` marks omitted text.
- The documents and their Markdown ("Heading", "List item", "Col A", "link") are placeholders. They are not real files or real MarkItDown output, and no counts, speeds or accuracy figures are shown, because the README gives none.
- The README's own limits are on screen: it is not aimed at high-fidelity conversion for human readers, and image captions and audio transcripts rely on web-hosted services.
- The text about the skill itself (the four steps, `output.mp4`, the `verify.py` result) describes this production run.
