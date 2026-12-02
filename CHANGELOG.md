# Changelog

## v0.3.3 — 2026-12-03

- Added a 30-second, 16:9 demo made from the README of Post-Quantum Blockchains, a source-checked tracker by the same author. It shows the whole run: README excerpt, quotes lifted into `facts.json`, the film, and each on-screen line beside its source quote. Made with Claude Code from the README pinned to the tracker's December 2 website update; 30 facts pass `verify.py`. Each tile is one real chain with its own icon, lit from the tracker's data by its own `build_site.py`, and the scene refuses to render if a lit-tile, bubble or icon count differs from its caption. The film ends on the tracker's live website. Soundtrack: an original 128 BPM track synthesised by `music.py`, no third-party audio.
- README: new first screen with the demo, a one-line install for Claude Code and Codex, and what the skill is, who it's for and how it differs.
- `preview_browser.py` now sizes the page to the scene, so 16:9 scenes wider than 1080 px are no longer cropped in preview frames.

## v0.3.2 — 2026-10-09

- Split the installable skill into a small package within the same repository. The main branch keeps the case-study gallery; the `skill-only` branch carries just the instructions, runtime scripts, references, dependencies, and fonts.
- Added a package sync check and CI publication so the lightweight branch follows verified main-branch changes.
- Verified the public skills CLI installation path from a clean directory.

## v0.3.1 — 2026-10-09

- Added ripgrep as a held-out, commit-pinned GitHub case after the first four films. Its 9:16 file storm visualizes recursive search, ignore filtering, and matching lines without fake result data or benchmark numbers.
- Added an animated GitHub README showreel assembled from the already rendered case studies.

## v0.3.0 — 2026-10-08

- Reworked the skill's art-direction gate: research the product mechanism and industry, compare two visual approaches, then storyboard distinct camera, motion, and peripheral facts before rendering.
- Added optional local browser-canvas/FFmpeg renderer for authored scenes and a three-frame preview tool; the original Pillow renderer remains supported.
- Added four 1080×1350 source-backed films: uv dependency traversal, DuckDB file-to-query flow, Tailscale illustrative private mesh, and a redesigned GapMine evidence-to-opportunity reveal.
- Added direction briefs, editable scenes, evidence manifests, audio, MP4s, and contact sheets for all four cases; identified the earlier shared-layout films as a first-generation baseline.

## v0.2.0 — 2026-10-08

- Added the 4:5 GapMine cinematic concept film with source-checked public homepage numbers, visible signal flow, and original audio.
- Added six GitHub showcase films with distinct central scenes and source-backed product details in the surrounding dashboard. Repository Stars and Forks are labeled as dated GitHub snapshots.
- Added a source → transformation → output visual gate, a mobile-size review gate, and a requirement that dashboard panels contain real product facts rather than decorative charts.
- Added evidence manifests and verification coverage for all six GitHub films; accepted thousands separators while still rejecting altered numeric values.

## v0.1.0 — first public release

- Source-backed agent workflow for short editable motion videos.
- Local ingestion for GitHub, websites, PDF, DOCX, text, and optional OCR images.
- Pillow/FFmpeg rendering, original procedural audio, and evidence/video checks.
- Cinematic uv example and English/Chinese dashboard examples from a fictional Word brief.
- Full English and Simplified Chinese READMEs, translation rules, privacy notes, and a social preview asset.
- Automated tests on Python 3.11 and 3.12.
