# Post-Quantum Blockchains · claims pass an evidence gate and become a source-checked map

**Source.** The README of [Balance0014/post-quantum-blockchains](https://github.com/Balance0014/post-quantum-blockchains) on the `pages-tracker` branch, pinned to commit `1f3dfee`, extracted with `scripts/ingest.py` on 2026-11-28 07:31 UTC. Every tracker word and number on screen is a `display` value in `facts.json`, and each one has an exact README excerpt. The tracker's website is not live yet, so the film shows no website address; the only tracker link on screen is the repository.

**Who and why.** People who hold or build on a blockchain and want to know whether it uses post-quantum cryptography today, and for what. The README's point is the evidence bar: every claim needs a public primary source (release notes, a specification, governance records or code pinned to a commit) and a clear status, and an announcement or press coverage isn't enough on its own. The result is a map with a date on every entry: across 25 listed projects, 20 use a post-quantum scheme on their default transaction path, 4 offer it only as an opt-in account, lock or demo, and 1 isn't on mainnet yet.

**Input → mechanism → output.** Claims about chains, each carrying where it came from → a gate that only lets a claim through with a public primary source, which then gets a status stamp and a check mark; announcements and press coverage bounce off → a map of 25 projects grouped by status, plus the stage scale used for the largest chains.

**This film is also the demo of the skill.** Same frame as the skill's other launch film: a four-step rail across the top (read the source, quote the facts, render the film, check every line). Act 1 shows the real README excerpt and lifts the quoted phrases into `facts.json`. Act 2 is the tracker film. Act 3 lays each on-screen line beside its README quote. The frame text about the skill describes this production run, not the tracker.

**Concepts considered.**

1. *Quantum countdown clock.* A clock ticking toward "Q-day" with chains lighting up. Rejected: it implies a forecast of when quantum computers will break today's signatures, which the README never makes.
2. *Safety meter.* Each chain gets a shield that fills from red to green. Rejected: it reads as a verdict that a chain is safe, and the README says plainly that the map isn't a security ranking.
3. *Evidence gate (chosen).* Claim cards slide toward a vertical gate. A card whose source tag is a primary source crosses; on the far side of the gate the same card is already a map entry with its status and a check mark. Announcement and press cards hit the gate and fall back. Entries collect in `data/projects.json`, then fold into the 25-tile map.

**Storyboard.**

- 0–6 s, input. A prompt types out. The README excerpt appears; a highlighter marks seven quotes, and each one flies into a `facts.json` row.
- 6–9.4 s. A render sweep wipes into the film: the name, "A source-checked map of post-quantum cryptography in blockchains", and claim cards drifting in from the left in two depth layers.
- 9.4–17.4 s, mechanism. Six cards meet the gate one after another: release notes, an announcement, a specification, press coverage, code pinned to a commit, governance records. Primary sources cross and get a status; the two that aren't primary sources bounce off while "An announcement or press coverage isn't enough on its own" shows along the bottom.
- 17.4–23.5 s, output. More primary-source cards stream through and fill `data/projects.json`. The entries fold into a 5 × 5 map: 20 tiles on by default, 4 opt-in (Nexus, Starknet, Algorand, Nervos CKB) and 1 on testnet (QANplatform), dated November 27, 2026. Under it, the 0-to-5 stage scale with the README's own badge example, "Algorand: post-quantum stage 4 of 5", and the README's limit: not a security ranking or a price signal.
- 23.5–30 s, check and end card. The film shrinks to the left; the source-check ledger ticks each line against its README quote; end card with the skill's name and repository.

**Sound.** `scripts/sound.py` bed with cues at the render sweep, each card reaching the gate, and the source check.

**Evidence boundary.** The claim cards and the rows in `data/projects.json` are placeholders: they carry real source types and statuses from the README, but no project's real claim. The map's 20 default tiles are unnamed because the README summary names only the opt-in and testnet projects. The stage scale shows only the scale and the README's badge example; no other chain's stage is shown, because the README gives none. No scheme names, no "safe" verdicts, no dates beyond the README's data date, and nothing about prices.
