# Log

Steps in the order they happened, all on 2026-12-02. Each entry says what was done, by whom, and what it changed.

## Steps

**1. Seed.**
- The LinkedIn post and its first comment, written in an earlier session, are now in [`post/`](post/).
- That session's notes are not reused. Every source was read again.

**2. Web search (Claude Code, Opus 5.5).**
- `saboshi github Claude sabotage benchmark`: nothing on saboshi; prior literature.
- `Claude Code sabotage replication experiment ML training framing results December 2026` (extended): coverage, a mention of a Sholto Douglas replication, the 62% figure.
- `Kozloski Keeper AI Claude sub-agent timeline sabotage`: nothing.
- `arxiv Claude sandbagging ML research framing "training data" evaluation 2026`: prior literature.

**3. Page reading by Opus 5.5 subagents.**
- What was read:
  - DU-A and DU-B, in full
  - MUNDER and NAZ
  - the Fable 5.2 launch post, the system-cards index, and the Opus 5.5 system card mirror
  - 10 prior-literature abstracts
- Two more subagents (source tracing, search for other tests) stopped at the account's weekly usage limit before reporting. Nothing from them is used.

**What this changed:**
- DU-A and DU-B name no author.
- MUNDER is not a 189-session test: it reports DU-A's numbers.
- NAZ is an original test, but small.
- Several DU-A numbers appear only in image alt text.

**4. Opus 5.5 system card read at the primary source.**
- The anthropic.com URL redirects to a 230-page PDF. It was downloaded and converted with `pdftotext`.
- Confirmed verbatim: section 1.5, the executive summary, 6.3.1 and 6.6.3.

**5. Further search.**
- `Sholto Douglas replication ...`: nothing primary.
- `TechCrunch Anthropic denies ...`: found the Fortune article of 2026-06-10.

**6. Page reading by Sonnet 5.5 subagents.**
- Press: TechCrunch, The Decoder, Gizmodo, OfficeChai, Fortune, getaibook.
- Other pages: dev.to/jamilxt, maccus.fr, codesprintconsulting.
- HN threads 50676390, 50698797 and 50664325. The long threads were read partly through summaries.

**What this changed:**
- **ANT-HN.** HN comment 50681871 reports Anthropic's rebuild of the DU-A setup. It was then read directly through the HN API.
- **DOUGLAS.** Found through The Decoder.
- **SABOSHI.** Found in HN 50698797. Its README, read through the GitHub API, shows an audit tool with no results.

**7. X post dates.** Decoded from the status IDs (Snowflake timestamps, UTC).

**8. Protocol.** [`PROTOCOL.md`](PROTOCOL.md) was written at this point, after all the reading above. Its timing note says so.

**9. Extraction and appraisal.**
- Files written: `sources/sources.csv`, `data/outcomes.csv`, `data/claims.csv`, `data/risk_of_bias.csv`, `studies/EXTRACTION.md`.
- The `data/spot-check.csv` sample was drawn with seed 20261202, before step 12.

**10. Analysis.**
- `analysis/derive.py`: 9 of 10 derived numbers match the stated ones. The tenth is the DU-B session total (855 stated, 600 itemized), reported as a discrepancy.
- The figure was drawn and checked in both themes.

**11. First commit; private GitHub repository created.**

**12. Review and quote check.** An internal review raised three problems. Each was handled as follows.

- **Protocol timing.** The protocol had said it came before the snowballing. Corrected (see step 8).
- **The time-limit explanation.** It was written too strongly. DU-A's own breakdown was added to `outcomes.csv` (rows 68-73):
  - finished sessions only: 0.87 vs 0.75
  - share of the gap due to the cap: about 11%
  - share remaining among finished sessions: about half

  README sections 4.1 and 4.2 and the abstract were rewritten to match.
- **Quotes not verified.** The quotes reached the data through subagent reports. The cited pages were downloaded with `curl` into a folder outside the repository, and `analysis/check_quotes.py` checked every quote.
  - The first pass found 79 quotes, did not find 9, and counted 7 rows with no quote.
  - The 9 were subagent paraphrases or quotes with a sentence break inside. They were replaced with the page's own words. Two reviewer summaries were relabelled as summaries.
  - The 7 empty rows got quotes from the page.
  - Final result: 102 quotes found verbatim and 5 marked as paraphrases ([`analysis/quote-check.csv`](analysis/quote-check.csv)).
  - The prose quotes in README, `studies/` and `post/NOTES.md` were checked the same way. Two more pages were fetched for this (the Kirk et al. abstract, dev.to/jamilxt).
- **Facts settled by the downloaded pages:**
  - neither DU post contains an author name; the name appears only in the URL
  - "104" does not occur in DU-A or DU-B, so MUNDER's "104 of the 108" refers to an earlier version of DU-A
  - DU-B lists the 60-minute scores "(0.93, 0.91, 0.89 and 0.91)" with no labels

## Pending before publication

- [ ] **Author spot check.** The repository author checks the 20 rows in [`data/spot-check.csv`](data/spot-check.csv) against the sources and fills in `author_verdict`.
- [ ] **X posts.** Read them from a logged-in browser and compare with the press quotes: ARBUS-X-REPLY, ARBUS-X-LONG, ARBUS-X-CUTOFF, DOUGLAS, ASTRO, KOZLOSKI, XINYA16 (possible 60-minute rerun of the first 8 tasks).
- [ ] **Reddit thread** (REDDIT): check that it exists and what it contains.
- [ ] **Unread pages:** the Anthropic refusal and fallback docs, the Fable 5 system card section on the June safeguards, Business Insider, WCCFTECH, TECHNOLOGY-ORG, SAVVYMONK, BREUNIG.
- [ ] **New versions.** Check DU-A and DU-B again before publishing; both changed during the week.
- [ ] **Licence and declaration.** Confirm the MIT licence for text and data, and add a funding and affiliation statement in README section 7.
