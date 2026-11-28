# MarkItDown · documents pass through a plane and come out as Markdown

**Source.** The commit-pinned README of [microsoft/markitdown](https://github.com/microsoft/markitdown) at `ed178952`, extracted with `scripts/ingest.py` on 2026-11-28 06:59 UTC. Every product word on screen is a `display` value in `facts.json`, and each one has an exact README excerpt. This is an unofficial demo, not affiliated with Microsoft.

**Who and why.** MarkItDown is a Python utility for people who feed documents to LLMs or text-analysis pipelines. Its README says what sets it apart: it keeps document structure (headings, lists, tables, links) as Markdown rather than flattening everything to plain text, and it says plainly that it is not meant for high-fidelity conversions for human readers.

**Input → mechanism → output.** A mixed pile of files (PDF, PowerPoint, Word, Excel, images, audio, HTML, CSV/JSON/XML, ZIP, YouTube URLs, EPub) → each file is converted while its structure is kept: a big heading becomes `#`, bullet dots become `-`, grid cells become `|` pipes, an underlined link becomes `[text](url)` → one Markdown document that an LLM reads.

**This film is also the demo of the skill.** It is a 30-second, 16:9 film for a GitHub README, Hacker News and Reddit, so it opens and closes on the skill's own steps. A four-step rail across the top (read the source, quote the facts, render the film, check every line) stays on screen the whole time. Act 1 shows the real README excerpt and lifts the quoted phrases into `facts.json`. Act 2 is the MarkItDown film. Act 3 lays each on-screen line beside its README quote. The frame text about the skill describes this production run: the prompt, the commit, the files and the check. It is not a MarkItDown claim and is not in `facts.json`.

**Two concepts considered.**

1. *Crusher.* Documents fall into a funnel and come out as one plain text stream. Rejected: it shows flattening, which is the opposite of MarkItDown's point.
2. *Structure X-ray (chosen).* Each document slides through a vertical plane. The part left of the plane is still the rendered document. The part right of the plane is already Markdown, in the same box, so the viewer watches a heading bar turn into `#` and a grid turn into pipes as the file crosses. Converted sections then dock into a growing `document.md` panel.

**Storyboard.**

- 0–6 s, input. A prompt types out. The README excerpt appears; a highlighter marks seven quotes, and each one flies into a `facts.json` row.
- 6–9.4 s. A render sweep wipes into the film: title, "Files in, Markdown out", and the format cards drifting in from the left in two depth layers.
- 9.4–17.4 s, mechanism. Four hero documents (Word, Excel, HTML, PDF) cross the plane one after another. HEADINGS, LISTS, TABLES and LINKS light up as their markup crosses. The README's own command `markitdown path-to-file.pdf > document.md` runs along the bottom.
- 17.4–23.5 s, output. The rest of the formats stream through quickly, `document.md` grows, and Markdown tokens flow into an LLM node. Captions: "For LLMs and text analysis pipelines", "Markdown is token-efficient", the install command, and the README's own limit.
- 23.5–30 s, check and end card. The film shrinks to the left; the source-check ledger ticks each line against its README quote; end card with the skill's name and repository.

**Sound.** `scripts/sound.py` bed with cues at the render sweep, the first plane crossing and the source check.

**Evidence boundary.** The document contents ("Heading", "List item", "cell", "link") are placeholders, not real files or real conversion output. No file counts, speeds, accuracy or benchmark numbers are shown, because the README gives none. The format list is shown as the README lists it; the film does not claim every format converts equally well. Stars are not shown.
