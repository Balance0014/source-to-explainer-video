# Post-Quantum Blockchains · from the 43 largest chains to all 68, every number quoted

**Source.** The README of [Balance0014/post-quantum-blockchains](https://github.com/Balance0014/post-quantum-blockchains), pinned to commit `5be0bdf` (the tracker's December 2, 2026 website update), extracted with `scripts/ingest.py`. Every tracker word and number on screen is a `display` value in `facts.json`, and each one has an exact README excerpt. The tracker's website is live, so the film ends on its address, quoted from the README's "Open the website" link.

**Who and why.** People who hold or build on a blockchain and want to know whether they can use a post-quantum signature today. The README opens with three counts, data as of November 27, 2026: of the 43 largest blockchains (CoinGecko top 100 with their own network), 3 let holders use a post-quantum signature on mainnet today (NEAR Protocol, Bittensor and Algorand); of all 68 chains tracked, 26 offer post-quantum signatures on mainnet (19 by default, 7 opt-in); and 34 of the 68 had an official account or a core figure post about their quantum plans on X in the last 90 days, from 63 original posts, each checked. Behind the counts is the evidence bar: every claim needs a public primary source, and an announcement or press coverage isn't enough on its own.

**Input → mechanism → output.** Claims about chains → a gate that only lets a claim through with a public primary source; announcements and press coverage bounce off → the chains as tiles, each with its own icon: 43 largest, 3 lit; then all 68, 26 lit, split 19 by default and 7 opt-in → the posts on X behind the third count, each one checked → the website.

**This film is also the demo of the skill.** A four-step rail across the top (read the source, quote the facts, render the film, check every line). Act 1 shows the real README excerpt and lifts the quoted phrases into `facts.json`. Act 2 is the tracker film. Act 3 lays each on-screen line beside its README quote. The frame text about the skill describes this production run, not the tracker.

**Look.** The skill's own parts (the rail, the highlighter, the source check, the end card) stay amber. The film about the tracker takes the tracker website's look: its violet, its stage colours for "by default" and "opt-in", its six-step site mark, and each chain's icon on a white plate, grey until the chain lights up. Posts on X are gold so they never read as a stage.

**Concepts considered.**

1. *Quantum countdown clock.* A clock ticking toward "Q-day" with chains lighting up. Rejected: it implies a forecast the README never makes.
2. *Safety meter.* Each chain gets a shield that fills from red to green. Rejected: it reads as a verdict that a chain is safe, and the README says plainly that the map isn't a security ranking.
3. *Gate, then tiles (chosen).* A short evidence gate explains why the counts can be trusted, then the counts themselves as tiles that light up, so the two numbers the README leads with (43 → 3 and 68 → 26) are the story.

**Storyboard (30 s, cuts on the soundtrack's bars: 128 BPM, one bar = 1.875 s).**

- 0–5.6 s (bars 0–2), input. A prompt types out. The README excerpt appears; a highlighter marks seven quotes on the beat, and each one flies into a `facts.json` row.
- 5.6 s (bar 3). A render sweep wipes into the film: the site mark, the name, "A source-checked map of post-quantum cryptography in blockchains".
- 8.3–13.1 s, the bar. Four cards meet the gate, one every two beats: release notes and code pinned to a commit cross and get a status (on by default, opt-in) in `data/chains.json`; an announcement and press coverage bounce off while "An announcement or press coverage isn't enough on its own" shows along the bottom.
- 13.1 s (bar 7, the drop), the 43 largest. 43 icon tiles build; 3 light up in the website's violet; NEAR Protocol, Bittensor and Algorand appear as chips with their icons beside the sentence, dated November 27, 2026.
- 16.9 s (bar 9), all 68. 25 more tiles join; 26 in all light up in their stage colours; a bar splits them 19 by default and 7 opt-in.
- 20.6 s (bar 11), the highlight. Every tile goes dark, then the 34 chains with posts on X in the 90 days light up gold (20 of the 43 largest, 14 of the others); 63 post bubbles appear and each gets a check mark. Footer: not a security ranking or a price signal · projects can submit themselves · the site mark and balance0014.github.io/post-quantum-blockchains.
- 23.4 s (bar 12.5), check. The film shrinks to the left; the source-check ledger ticks each line against its README quote, the website address included.
- 26.25 s (bar 14), end card. The skill's name and repository, and below it the tracker's mark, name and website.

**Sound.** [`music.py`](music.py): an original 128 BPM electronic track synthesised with NumPy, no samples or third-party audio. Filtered intro under the facts, impact and groove at the render sweep, a snare-roll build under the gate, the drop on the first tiles, crashes on the 68 and on the posts, and a last drop on the end card.

**Evidence boundary.** The claim cards and the rows in `data/chains.json` are placeholders: they carry real source types and statuses from the README, but no chain's real claim. Each tile is one real chain with its own icon: the 43 largest in CoinGecko rank order, then the other 25 A–Z on a fresh row. Which tiles light in each scene comes from the tracker's data at the same commit, counted by `tiles.py` with the tracker's own `scripts/build_site.py` (`headline` for the 3 and the 26, `x_stats` for the 34 and the 63), and the scene throws an error instead of rendering if a lit-tile, bubble or icon count differs from its quoted caption or the tracker's data. Only the three chips carry names, because the README names only those three; six chains have no icon on the tracker and show their ticker. The post bubbles stand for the 63 posts; no post or account is shown. No scheme names, no "safe" verdicts, no dates beyond the README's data date, and nothing about prices.
