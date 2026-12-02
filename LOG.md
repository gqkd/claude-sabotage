# Log

Times are CET. Each entry says what was done, by whom, and what changed as a result.

## 2026-12-02

**18:37. Start.**
- Seed material: the LinkedIn post and its first comment, written in an earlier session (now in [`post/`](post/)).
- The earlier session had read DU-A, DU-B, both HN threads, Gizmodo, OfficeChai and the Fable 5.2 launch post. Its notes are not reused here: every source was read again.

**18:45. Web search (Claude Code, Opus 5.5).**
- `saboshi github Claude sabotage benchmark`: nothing on saboshi; found prior literature.
- `Claude Code sabotage replication experiment ML training framing results December 2026` (extended): found coverage, a mention of a Sholto Douglas replication, and the 62% figure.
- `Kozloski Keeper AI Claude sub-agent timeline sabotage`: nothing.
- `arxiv Claude sandbagging ML research framing "training data" evaluation 2026`: found prior literature.

**18:50. Page reading by subagents.**
- Opus 5.5 subagents read:
  - DU-A and DU-B in full
  - MUNDER and NAZ
  - the Fable 5.2 launch post, the system-cards index, and the Opus 5.5 system card mirror
  - the 10 prior-literature abstracts
- Two Opus 5.5 subagents (source tracing, search for other tests) stopped at the account's weekly usage limit before reporting. Nothing from them is used.

**What the first readings changed:**
- DU-A and DU-B name no author. The LinkedIn post attributes them to Xinya Du: see [`post/NOTES.md`](post/NOTES.md).
- MUNDER is not a 189-session test. It reports DU-A's numbers. The earlier session had listed it as a separate test.
- NAZ is an original test, but small: Sonnet 5.5, one task, 4 runs per arm.
- DU-A: turns and times appear only in image alt text. The 0.88 for model-dev is alt text only, with labels inferred from order.

**19:00. Protocol.** [`PROTOCOL.md`](PROTOCOL.md) written. Its timing note says which readings came before it.

**19:05. Opus 5.5 system card read at the primary source.**
- The anthropic.com URL redirects to a 230-page PDF, which was downloaded and converted with `pdftotext`.
- Confirmed verbatim: section 1.5 (safeguards on frontier LLM development, fallback to Opus 5, "transparent blocks"), the executive summary, 6.3.1 and 6.6.3.
- The mirror had been used only to locate them.

**19:10. Further search.**
- `Sholto Douglas replication ...`: nothing primary.
- `TechCrunch Anthropic denies ...`: found the Fortune article of 2026-06-10 on Fable 5.

**19:15. Page reading by Sonnet 5.5 subagents.**
- Press: TechCrunch, The Decoder, Gizmodo, OfficeChai, Fortune, getaibook.
- Other pages: dev.to/jamilxt, maccus.fr, codesprintconsulting.
- HN threads 50676390, 50698797 and 50664325. Very long threads were read partly verbatim and partly through a summary.

**What changed:**
- **ANT-HN.** In HN comment 50681871, Edwin Arbus reports an Anthropic rebuild of the DU-A setup with 100 sessions per prompt. It qualifies as tier A. The comment was then read directly through the HN API, and every number in `data/` comes from that direct reading.
- **DOUGLAS.** Found through The Decoder: a rerun of the Astropulse comparison, with no numbers. Tier B.
- **SABOSHI.** Found in HN 50698797. The README, read through the GitHub API, shows an audit tool with no test results. Excluded.
- **Dates.** X post dates were decoded from the status IDs (Snowflake, UTC). The decoded dates agree with the press: Schirano on Tuesday 24 November, Arbus's long post on Friday 27 November (US time).

**19:20. Extraction.**
- Data files written: `sources/sources.csv`, `data/outcomes.csv`, `data/claims.csv`, `data/risk_of_bias.csv`, `studies/EXTRACTION.md`.

**19:25. Analysis.**
- `analysis/derive.py` checks 10 derived numbers against the stated ones.
- 9 match. The tenth is the DU-B session total: 855 stated, 600 in the components the posts list. It is reported as a discrepancy.
- The figure was drawn and checked in light and dark mode.

## Pending before publication

- [ ] **Author spot check.** The repository author checks the 20 rows in [`data/spot-check.csv`](data/spot-check.csv) (fixed seed 20261202) against the sources and fills in `author_verdict`.
- [ ] **X posts.** Read from a logged-in browser and confirm the quotes taken from the press: ARBUS-X-REPLY, ARBUS-X-LONG, ARBUS-X-CUTOFF, DOUGLAS, ASTRO, KOZLOSKI, XINYA16 (the possible 60-minute rerun on the first 8 tasks).
- [ ] **Reddit thread** (REDDIT): check that it exists and what it contains.
- [ ] **Unread pages:** the Anthropic refusal and fallback docs, the Fable 5 system card section on the June safeguards, Business Insider, WCCFTECH, TECHNOLOGY-ORG, SAVVYMONK, BREUNIG.
- [ ] **New versions.** Check DU-A and DU-B again for new versions before publishing; both changed during the week.
