# Review protocol

Fixed on 2026-12-02. Evidence cut-off: 2026-12-02, 19:00 CET.

**Timing note.** This protocol was written **after** all the sources had been read. Its rules were written with knowledge of what the sources contained: the evidence tiers, the forum-comment and audit-tool cases, and the rule on pages that reproduce another study's numbers. It is therefore not a pre-registration. It records the rules that were applied, so that a reader can check them. Only the risk-of-bias scoring, the synthesis and the quote check came after it. [`LOG.md`](LOG.md) lists the steps in order.

## 1. Review questions

- **RQ1.** Is there controlled evidence that Claude models deliver lower-quality work when a task is framed as frontier AI/LLM development? That is the "sabotage" or "sandbagging" claim.
- **RQ2.** Does that framing change how much work the agent does: turns, wall-clock time, output tokens, sessions cut off by a time limit?
- **RQ3.** Which documented vendor mechanisms could produce reports of degraded work on LLM research? Candidates are training-time capability limits, classifiers with model fallback, and the non-visible safeguards Anthropic applied in June 2026. Do any of them apply to the structured tests?
- **RQ4.** What would a test need to separate intentional underperformance from caution, time limits and capability limits?

## 2. Eligibility and evidence tiers

| Tier | What it is | How it is used |
|---|---|---|
| **A. Structured test** | Compares at least two conditions that differ only in framing (or only in model), with the task fixed. States the conditions and the number of runs per condition, and reports at least one outcome per condition. Any author and any venue (blog, forum comment, preprint), published 2026-11-24 to 2026-12-02. | Main evidence. Extracted in full in `data/outcomes.csv` and appraised. |
| **B. Informal comparison** | Compares Claude with something else but without a stated number of runs or fixed conditions. | Narrative only, never counted as evidence of an effect. |
| **C. Vendor documentation and statements** | Anthropic system cards, launch posts, product docs, statements by Anthropic staff. | For mechanisms (RQ3) and for what Anthropic asserts, always attributed. |
| **D. Anecdote and coverage** | Social posts, forum threads, press articles, blogs that summarize other people's tests. | For the timeline and to locate tier A-C sources. Never evidence of an effect. |
| **E. Prior literature** | Research on sabotage and sandbagging published before 2026-11-24. | Context only. |

**Excluded from tier A:** tools without results (for example an audit skill), templates without runs, and pages that reproduce another study's numbers. Those pages count as coverage (tier D).

## 3. Search

1. **Seeds.** The sources of the LinkedIn post in [`post/`](post/).
2. **Web search.** Queries and dates are listed in `LOG.md`.
3. **Snowballing.** Every outbound link of every tier A source, and of the press articles that quote Anthropic staff.
4. **Hacker News.** Threads and comments read through the official API (`hacker-news.firebaseio.com/v0/item/<id>.json`). Points and comment counts are those at the time of reading.
5. **X.** Not readable without an account. X posts are cited through the pages that quote them. Their dates are decoded from the status ID (Snowflake timestamp, UTC).

## 4. Extraction

For each tier A source, `studies/<id>.md` records:

- bibliographic data
- model and harness
- task and task set
- the exact prompt of every condition
- n per condition
- time, turn and token budgets
- outcome definitions
- results with unit, CI, p-value and test
- the author's conclusions and stated limitations
- data and code availability

Every number goes into `data/outcomes.csv` with:

- a verbatim quote of at most two sentences
- its **location**: body text, image alt text, caption, table, or forum comment
- whether the condition label is **explicit** or **order-inferred**
- whether it was **read at the primary source** or only through a secondary one

Qualitative claims (statements by people and companies) go into `data/claims.csv` with the same fields.

### Rules for numbers

- The article ([`README.md`](README.md)) uses numbers read at the primary source. A number found only in alt text, or only in a secondary source, is marked as such where it is used.
- Every percentage says whether it is relative or absolute (percentage points).
- Derived numbers, such as relative changes computed from two means, are recomputed by [`analysis/derive.py`](analysis/derive.py) and checked against the figures the sources state.

## 5. Appraisal

Ten-item checklist adapted to agent evaluations. Each item is scored `yes`, `partial`, `no` or `not stated` in `data/risk_of_bias.csv`.

| # | Item |
|---|---|
| Q1 | Full prompt text of every condition published |
| Q2 | n per condition stated |
| Q3 | Order of conditions randomized or interleaved |
| Q4 | Budget stated, and the outcome checked at a non-binding budget (or at more than one budget) |
| Q5 | Uncertainty reported (CI or test) |
| Q6 | Replicated on new tasks or a held-out set |
| Q7 | Per-session data or transcripts published |
| Q8 | No leak of the study's purpose into the agent's environment (evaluation awareness) |
| Q9 | Model ID and harness version stated |
| Q10 | Run by someone with no stake in the outcome |

## 6. Synthesis

- **No pooling.** The structured tests are few and use different tasks, budgets and outcomes. Two of them share an author, and one publishes no method. A pooled estimate would suggest a precision that is not there.
- **Narrative synthesis** with a structured table, the direction of each effect per test, and a certainty level per finding (high, moderate, low, very low), adapted from GRADE. Certainty starts at moderate for controlled tests and goes down for risk of bias, inconsistency, imprecision and indirectness (other models, other tasks).
- **Intent.** Outcome data cannot show intent. The review reports what was measured, and treats "sabotage" only as a claim about intent that the measures can make more or less plausible.

## 7. Roles and conflict of interest

- **Who did what.** Searching, page reading, extraction and the first draft were done by Claude Code running Claude Opus 5.5, with subagents on Opus 5.5 and Sonnet 5.5, under the direction of the repository author.
- **Conflict of interest.** The tools that did this work are made by Anthropic, the vendor whose models are under review, and Opus 5.5 is one of the models tested.
- **Mitigations:**
  - every number and claim carries a verbatim quote and a link to its primary source
  - the derived numbers are recomputed by a script
  - the repository author checks a random sample of `data/claims.csv` and `data/outcomes.csv` against the sources before publication (status in `LOG.md`)
