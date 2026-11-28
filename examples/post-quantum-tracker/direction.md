# Post-Quantum Blockchains · from the 43 largest chains to all 67, every number quoted

**Source.** The README of [Balance0014/post-quantum-blockchains](https://github.com/Balance0014/post-quantum-blockchains) on the `pages-tracker` branch, pinned to commit `c683fb2`, extracted with `scripts/ingest.py`. Every tracker word and number on screen is a `display` value in `facts.json`, and each one has an exact README excerpt. The tracker's website is not live yet, so the film shows no website address; the only tracker link on screen is the repository.

**Who and why.** People who hold or build on a blockchain and want to know whether they can use a post-quantum signature today. The README opens with three counts, data as of November 27, 2026: of the 43 largest blockchains (CoinGecko top 100 with their own network), 3 let holders use a post-quantum signature on mainnet today (NEAR Protocol, Bittensor and Algorand); of all 67 chains tracked, 26 offer post-quantum signatures on mainnet (19 by default, 7 opt-in); and 34 of the 67 had an official account or a core figure post about their quantum plans on X in the last 90 days, from 61 original posts, each checked. Behind the counts is the evidence bar: every claim needs a public primary source, and an announcement or press coverage isn't enough on its own.

**Input → mechanism → output.** Claims about chains → a gate that only lets a claim through with a public primary source; announcements and press coverage bounce off → the chains as tiles: 43 largest, 3 lit; then all 67, 26 lit, split 19 by default and 7 opt-in → the posts on X behind the third count, each one checked.

**This film is also the demo of the skill.** A four-step rail across the top (read the source, quote the facts, render the film, check every line). Act 1 shows the real README excerpt and lifts the quoted phrases into `facts.json`. Act 2 is the tracker film. Act 3 lays each on-screen line beside its README quote. The frame text about the skill describes this production run, not the tracker.

**Concepts considered.**

1. *Quantum countdown clock.* A clock ticking toward "Q-day" with chains lighting up. Rejected: it implies a forecast the README never makes.
2. *Safety meter.* Each chain gets a shield that fills from red to green. Rejected: it reads as a verdict that a chain is safe, and the README says plainly that the map isn't a security ranking.
3. *Gate, then tiles (chosen).* A short evidence gate explains why the counts can be trusted, then the counts themselves as tiles that light up, so the two numbers the README leads with (43 → 3 and 67 → 26) are the story.

**Storyboard (30 s).**

- 0–6 s, input. A prompt types out. The README excerpt appears; a highlighter marks seven quotes, and each one flies into a `facts.json` row.
- 6–9 s. A render sweep wipes into the film: the name, "A source-checked map of post-quantum cryptography in blockchains", and claim cards drifting in.
- 9–13.9 s, the bar. Four cards meet the gate: release notes and code pinned to a commit cross and get a status (on by default, opt-in) in `data/chains.json`; an announcement and press coverage bounce off while "An announcement or press coverage isn't enough on its own" shows along the bottom.
- 13.8–17.3 s, the 43 largest. 43 tiles build; 3 light amber; NEAR Protocol, Bittensor and Algorand appear as chips beside the sentence, dated November 27, 2026.
- 17.3–20.4 s, all 67. 24 more tiles join; 26 in all light up; a bar splits them 19 by default and 7 opt-in.
- 20.4–23.5 s, the highlight. Every tile goes dark, then the 34 chains with posts on X in the 90 days light up (20 of the 43 largest, 14 of the others); 61 post bubbles appear and each gets a check mark; "34 of the 67 had an official account or a core figure post about their quantum plans on X in the last 90 days". Footer: not a security ranking or a price signal · projects can submit themselves · the repository.
- 23.5–30 s, check and end card. The film shrinks to the left; the source-check ledger ticks each line against its README quote; end card with the skill's name and repository.

**Sound.** `scripts/sound.py` bed with cues at the render sweep, the gate, the 3 tiles lighting, the 67, the posts and the source check.

**Evidence boundary.** The claim cards and the rows in `data/chains.json` are placeholders: they carry real source types and statuses from the README, but no chain's real claim. Each tile is one real chain: the 43 largest in CoinGecko rank order, then the other 24 A–Z on a fresh row. Which tiles light in each scene comes from `data/chains.json` at the same commit, counted with the tracker's own `scripts/build_site.py` (`headline` for the 3 and the 26, `x_stats` for the 34 and the 61), and the scene throws an error instead of rendering if a lit-tile or bubble count differs from the number in its quoted caption. Tiles carry no names; only the three chips do, because the README names only those three. The post bubbles stand for the 61 posts; no post, account or website address is shown. No scheme names, no "safe" verdicts, no dates beyond the README's data date, and nothing about prices.
