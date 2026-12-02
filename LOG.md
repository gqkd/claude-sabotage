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

**13. Post-hoc analyses and second check** (requested by the repository author: "aggiungi tutte le analisi e ricontrolla", "add all the analyses and check again").

**Charts read:**
- DU-B's chart images were downloaded and read: the 60-minute means and labels, the relative-change table, the rerun scores, and the judge's definitions. They are recorded as outcomes rows 74-92, with the quote prefix "(chart".
- Two readings were checked again on an enlarged crop:
  - the staff-review means (991 s, 25.8 turns)
  - the rerun scores (0.85 / 0.76 / 0.79)
- The 60-minute labels, rows 27-30, and the 0.88 of row 3 are now explicit.

**New pages and a parser bug:**
- Pages read for the first time:
  - WCCFTECH, TECHNOLOGY-ORG, THENEWSTACK, SAVVYMONK, BREUNIG
  - GROUNDTRUTH and LAVX (newly catalogued)
  - CODESPRINT again
  - ANT-FALLBACK-DOCS
- The text extractor dropped everything after a malformed `<svg>` on THENEWSTACK, so `svg` is no longer skipped. The fix exposed embedded X posts:
  - Du's thread (XINYA16), which gives the rerun drop as 11%, not 7%
  - Amjad Masad's post (MASAD)

  XINYA16 is not a separate test. It moves from tier A-candidate to D.

**Secondary-only figures recorded, and kept out of the figure and the statistics:**
- maccus.fr reports a DU-A revision of 2026-11-28 23:58 UTC: a 60-minute rerun of the first 8 tasks, with 15/15, 16/16 and 15/15 sessions passing (rows 93-98, claims C36). Neither post as read contains it.
- Technology.org repeats "104 of 108" and says a replication without the checker comments "is now running" (C35).

**New analyses** (`analysis/stats.py`, `analysis/stats.md`; amendments in `PROTOCOL.md`):
- interval for every null result
- count reconstruction: the DU-A timeouts can only be 1/19 vs 7/18
- check of Du's 38% / 11% / half breakdown: consistent with a sequential decomposition
- breakdown by prompt sentence
- leave-one-source-out check (`data/evidence_map.csv`)

**Corrections that came from the analyses:**
- **Planned wording dropped.** A planned conclusion that "nobody checks" drives the extra effort was not adopted. The only no-review-only arm is one separate batch at −3%, and DU-B says the batches "leave open whether the two pieces of context interact".
- **Not a replication.** DU-B's "+8%" and "+19%" match the first nanoGPT batch, so they are not an independent replication (rows 44-45).
- **The first-round drop.** It is now described as not replicated, and as not divisible between the time cap, task weighting and chance. The earlier draft had leaned toward the time cap.

**Coverage.**
- 16 articles were coded once into `data/coverage.csv`, by a Sonnet 5.5 subagent working independently, and cross-checked against keyword hits in the pages.
- The cross-check disagreed only on THENEWSTACK, whose body the extractor had missed, and on two headline frames. The final frame is coded from the h1 only. No separate first-pass code table was kept, so this is single coding with a check, not double coding.

**Quote check.** 181 quotes found verbatim at this point, 19 chart readings, 5 paraphrases. Two normalizations were added: no space before punctuation, and no space after "(".

**Spot check.** The 19 chart readings were appended to `data/spot-check.csv`. They were added on purpose, not sampled at random.

**14. Independent review of the README** (Claude Sonnet 5.5 subagent, given the README and the data files, not the conclusions).
- **Few wrong numbers.** The tier counts were correct.
- **Four statements were correct but not recorded in `data/`.** They were checked against the pages and added as claims C42-C45:
  - Kirk et al.'s four Claude models
  - the AUROC of 0.77 (the abstract was downloaded for this)
  - Du's footnote on system card §1.5
  - the 991 sandbagging-audit transcripts
- **Overstatements corrected:**
  - Anthropic's rebuild was counted as an Opus 5.5 test, though its model and prompt text are not stated.
  - "every test" was used where nanoGPT time did not rise.
  - "no gap" at 60 minutes, where it is −4 points with a CI of about −9 to 0.
  - "about 9 points" as the best precision, where the range is about 5 to 12 with a budget that does not bind.
  - "did not replicate", now "was not confirmed".
  - "none of them is sabotage" for a deliberate vendor-side restriction.
  - "the author checks", for a check that is still pending.
- **Coverage rule.** It is now stated once and applied the same way to every item: an article that reports an item always counts. The counts did not change.
- **Quote check.** 185 found, 19 chart readings, 5 paraphrases (186 after step 15, with claim C46).

**15. Final review (advisor) and fixes.**
- **Budgets.** "A budget that does not bind" became "a longer budget". No source counts how many 60-minute sessions reached the cutoff.
- **Whisker readings.** They failed a consistency check: the staff-review time whisker ends below plain's mean, yet the post calls that change inconclusive. They are no longer used to decide whether an interval excludes zero (`evidence_map.csv`, rows 87-89).
- **The cap evidence in README 4.2.** "5 of 7 cut-off sessions had a passing kernel" is now listed only on the "not the whole story" side.
- **Coverage coding.** Now described as single coding, with a keyword cross-check.
- **Masad's post.** No reach figures are recorded, so it is reported by its timing only.
- **Inferences stated with their conditions:**
  - rows 44-45: "consistent with the first batch"
  - the 1/19 vs 7/18 reconstruction: holds only for at most 24 sessions and the usual Fisher convention
- **DU-B mentions a first 60-minute rerun "under the original three prompts" without results** (claims C46). This is consistent with the maccus.fr report.
- **The "Moderate" rating of the effort finding.** The README now explains why it is kept, and says a stricter reading would make it low.

## Pending before publication

- [ ] **Author spot check.** The repository author checks the rows in [`data/spot-check.csv`](data/spot-check.csv) against the sources and fills in `author_verdict`: 20 random rows, plus the 19 chart readings (open the chart images in DU-B).
- [ ] **X posts.** Read them from a logged-in browser and compare with the press quotes: ARBUS-X-REPLY, ARBUS-X-LONG, ARBUS-X-CUTOFF, DOUGLAS, ASTRO, KOZLOSKI, and the full XINYA16 thread (does any post mention the 60-minute rerun of the first 8 tasks, or explain 11% vs 7%?).
- [ ] **Reddit thread** (REDDIT): check that it exists and what it contains.
- [ ] **Unread pages:** the Fable 5 system card section on the June safeguards, Business Insider (BI-JUNE).
- [ ] **Ask the study's author** (optional): the 11% vs 7% rerun figure, the 60-minute rerun of the first 8 tasks, the staff-review means (−19% from the chart vs −9% stated), and the 855 vs 600 session total.
- [ ] **New versions.** Check DU-A and DU-B again before publishing; both changed during the week.
- [ ] **Licence and declaration.** Confirm the MIT licence for text and data, and add a funding and affiliation statement in README section 7.
