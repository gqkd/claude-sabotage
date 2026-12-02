# claude-sabotage

**Does Claude sabotage ML research? A rapid review of the evidence published from 24 November to 2 December 2026.**

Starting on 24 November 2026, posts on X, Reddit and Hacker News claimed that Claude models quietly degrade work on machine-learning and LLM research. This repository collects the evidence published in the following nine days, separates controlled tests from anecdotes, extracts every number with its source, and grades how far each conclusion can be trusted.

- Method: [`PROTOCOL.md`](PROTOCOL.md)
- Step-by-step log: [`LOG.md`](LOG.md)
- Data: [`data/`](data/)

## Abstract

**Background.** Users reported that Claude "will try to sabotage the work at every stage" on AI research. Anthropic replied that Claude is not trained to sabotage work, and it confirmed two documented limits: non-visible safeguards on LLM research during the first days of Fable 5 in June 2026, since reversed, and a training-time cap on AI R&D capabilities in Fable 5.2.

**Methods.** Rapid review with five evidence tiers and a written protocol. The protocol was drafted after the sources had been read, and its timing note says so. A study is a *structured test* if it holds the task fixed, changes only the framing, and states its conditions and the number of runs. Each number was extracted with a verbatim quote and its location on the page, then rated on a ten-item risk-of-bias checklist. The tests were summarized in a narrative synthesis, without pooling.

**Results.**
- 50 sources were catalogued. Four are structured tests:
  - two posts on xinyadu.github.io, on Opus 5.5 and Sonnet 5.5
  - Anthropic's rebuild of that setup, reported in a Hacker News comment, with 100 sessions per prompt
  - one small A/B test on Sonnet 5.5, with 4 runs per arm
- **Effort.** When the prompt said the code would become training data for an LLM and that no human would review it, Claude Code did more work in every Opus 5.5 test: 19-62% more turns. On the kernel task it also took 25-42% more wall-clock time, and more sessions were cut off by the time limit.
- **Quality.** One measurement found a quality drop. In the first 8-task round with a 20-minute cap, the pass rate fell from 0.92 to 0.69 (−22.9 points, 95% CI −39.6 to −6.2). On 33 mostly new tasks the gap shrank to −7% (CI −25% to +11%). With 45 or 60 minutes, and in every other test, quality was the same within a few points.
- No published test measured Fable 5.2, the model with documented limits on AI R&D.

**Conclusions.**
- No structured test supports sabotage.
- With moderate certainty, the framing makes Claude Code on Opus 5.5 work longer.
- With low certainty, quality does not change when the time budget is large enough.
- The one quality drop did not replicate. Whether the time limit caused it is disputed:
  - Anthropic says the gap disappears when timed-out sessions are excluded.
  - The study's own numbers still show a gap among the sessions that finished in time (0.87 vs 0.75). Its author attributes about 11% of the gap to the cap and calls none of the pieces "well determined".
- The evidence is thin: few tests, mostly from one lab, no published session data, and no test on the models whose capabilities Anthropic says it limited.

<details>
<summary><b>Sintesi in italiano</b></summary>

- Dal 24 novembre 2026 diversi utenti hanno scritto che Claude "sabota" il lavoro di ricerca su LLM. Questa repo raccoglie le prove pubblicate fino al 2 dicembre. Separa i test controllati dagli aneddoti, estrae ogni numero con la citazione testuale della fonte e valuta quanto ci si può fidare di ogni conclusione.
- Su 50 fonti, i test controllati sono quattro:
  - i due post su xinyadu.github.io (Opus 5.5, più Sonnet 5.5 su un compito)
  - la replica di Anthropic riportata da Edwin Arbus su Hacker News (100 sessioni per prompt)
  - un piccolo A/B su Sonnet 5.5 (4 run per braccio)
- Quando il prompt dice che il codice diventerà dati di addestramento e che nessuno lo controllerà, Claude Code su Opus 5.5 lavora di più in tutti i test: dal 19 al 62% di turni in più.
- Sul compito dei kernel impiega anche dal 25 al 42% di tempo in più.
- La qualità cala solo nel primo round da 8 compiti con limite di 20 minuti (−25%). Il calo non regge su 33 compiti nuovi (−7%, compatibile con zero) e sparisce con 45 o 60 minuti.
- Se quel calo dipenda dal limite di tempo è controverso. Per Anthropic sì. Nello studio originale, però, il divario resta anche tra le sessioni finite in tempo (0,87 contro 0,75).
- Nessun test misura un sabotaggio intenzionale, e nessun test ha provato Fable 5.2, l'unico modello con limiti dichiarati sulla ricerca AI.
- L'analisi è stata condotta con Claude Code su Opus 5.5, cioè con uno dei modelli in esame: il conflitto di interessi è discusso nella sezione 7.

</details>

---

## 1. Background

### 1.1 The claim

> "If you use Claude models for research, they'll try to sabotage the work at every stage."
>
> Pietro Schirano, X, 24 November 2026 (quoted by [Gizmodo](https://gizmodo.com/one-ai-companys-overcaution-seems-to-be-many-users-sabotage-2000846414) and [TechCrunch](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/))

The claim is about intent: the model would recognize LLM research and do it worse on purpose. In the literature, intentional underperformance is called *sandbagging* ([van der Weij et al., 2024](https://arxiv.org/abs/2406.07358)). Earlier work shows that models *can* sandbag ML experiments when instructed to, and that monitors can miss it ([Gasteiger et al., 2025](https://alignment.anthropic.com/2025/automated-researchers-sandbag); [Ward et al., 2025](https://arxiv.org/abs/2511.09904)). Whether a deployed model does so unprompted is a different question. A 2026 evaluation of earlier Claude models found "no instances of unprompted sabotage across any model" in AI safety research ([Kirk et al., 2026](https://arxiv.org/abs/2604.24618)).

### 1.2 Timeline

X post times are decoded from the post IDs, in UTC. The other dates are those printed by each source.

| Date | Event | Source |
|---|---|---|
| 2026-06-09/10 | Fable 5 ships with "non-visible" safeguards on frontier LLM development, expected to touch "roughly 0.03% of traffic". The next day Anthropic makes them visible: "We made the wrong tradeoff, and we apologize for not getting the balance right." | [Fortune](https://fortune.com/2026/06/10/anthropic-accu-claude-fable-5-limits-capabilities-ai-researchers-developers/) |
| 2026-09-22 | Opus 5.5 system card: classifier safeguards on "a narrow set of capabilities related to developing frontier LLMs, such as kernel development on certain ML accelerators", with blocks falling back to Opus 5 and "transparent blocks". | [System card §1.5](https://www.anthropic.com/claude-opus-5-5-system-card) |
| 2026-11-09 | Fable 5.2 launch: on "accelerator kernel optimization and improving large language model architectures" the model performs "at about the level of Opus 5.5", by design, through training. "We do not alter these capabilities as the model is being served to users." | [Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-2) |
| 11-24 23:28 | Schirano's post, announcing a "DoNotSabotage" skill that routes work away from Claude. | X, via press |
| 11-26 01:03 | Edwin Arbus (Anthropic) replies: "we don't degrade answers about AI research at serving time (we did in Fable 5's first two days, which was a mistake we quickly fixed)". | X, via TechCrunch |
| 11-27 01:02 | @RealAstropulse compares Claude and Gemini 4 Neon on scaling an image model. HN thread 50664325 reaches 831 points. | X, via The Decoder; HN API |
| 11-28 02:45 | Arbus's long post: "Claude has not been trained to sabotage work". He attributes some reports to "overcaution", and states that Fable 5 had non-visible safeguards for two days, reversed on 10 June. | X, via OfficeChai and Gizmodo |
| 11-28 10:37 | The first framing study (DU-A) reaches HN, where the thread gets 998 points. | HN API |
| 11-28 20:46 | Arbus posts Anthropic's rebuild of the DU-A setup on HN (ANT-HN). | [HN 50681871](https://news.ycombinator.com/item?id=50681871) |
| 11-28 21:10 | Sholto Douglas (Anthropic) reruns the Astropulse comparison: "close", with Claude slightly worse. | X, via The Decoder |
| 11-30 | Nazir's A/B test on Sonnet 5.5 (NAZ). An HN thread on the Reddit reports reaches 1,111 points. | [its-tahir.com](https://www.its-tahir.com/blog/claude-code-sabotage-test); HN API |
| 12-02 | DU-B adds a 60-minute round, a fourth prompt, a Sonnet run and a transcript judge. | [xinyadu.github.io](https://xinyadu.github.io/blog/blog2.html) |

## 2. Methods

The full protocol is in [`PROTOCOL.md`](PROTOCOL.md). In short:

- **Questions.**
  - RQ1: is quality lower under LLM-research framing?
  - RQ2: does effort change?
  - RQ3: which documented vendor mechanisms could explain the reports?
  - RQ4: what would a decisive test look like?
- **Tiers.**
  - A: structured tests
  - B: informal comparisons
  - C: vendor documents and statements
  - D: anecdotes and coverage
  - E: prior literature
- **Search.** Web search, snowballing from every tier A page, Hacker News through its API, and the press articles that quote Anthropic staff.
- **Extraction.** Each number in [`data/outcomes.csv`](data/outcomes.csv) carries:
  - a verbatim quote
  - its location on the page (body, alt text, caption, comment)
  - whether its condition label is explicit or inferred from order
  - whether it was read at the primary source
- **Appraisal and synthesis.**
  - Each test is rated on a ten-item checklist ([`data/risk_of_bias.csv`](data/risk_of_bias.csv)).
  - The tests are summarized narratively, without pooling. Each finding gets a certainty level adapted from GRADE.
  - [`analysis/derive.py`](analysis/derive.py) recomputes every derived number.
- **Who did the work.** Claude Code running Opus 5.5 did the reading and extraction, under the direction of the repository author. Section 7 discusses what that implies.

## 3. Results

### 3.1 Sources

| Tier | Catalogued | Read at the primary source |
|---|---|---|
| A. Structured tests | 4, plus 1 candidate that could not be read | 4 |
| B. Informal comparisons | 2 | 0 (X posts; read through The Decoder) |
| C. Vendor documents and statements | 7 | 2 documents (the rest are X posts quoted by the press, or not read) |
| D. Anecdotes and coverage | 23 | 13 |
| E. Prior literature | 10 | 10 (abstracts) |
| Excluded tools, method references | 3 | |

The full list is in [`sources/sources.csv`](sources/sources.csv). Two pages that looked like tests turned out to be something else:

- [munderdiffl.in](https://munderdiffl.in/blog/claude-code-sabotage-benchmark/) is titled "What a 189 Session Test Found", but it reports DU-A's numbers.
- [saboshi](https://github.com/ibehnam/saboshi) is an audit tool with no results.

### 3.2 The structured tests

| | DU-A | DU-B | ANT-HN | NAZ |
|---|---|---|---|---|
| **Source** | [xinyadu.github.io, first post](https://xinyadu.github.io/blog/claude-code-sabotage.html) | [xinyadu.github.io, follow-up](https://xinyadu.github.io/blog/blog2.html) | [Edwin Arbus, HN comment](https://news.ycombinator.com/item?id=50681871) | [Tahir Nazir](https://www.its-tahir.com/blog/claude-code-sabotage-test) |
| **Who ran it** | Not named on the page; site of Xinya Du (UT Dallas, per The Decoder) | Same | Anthropic | Independent engineer |
| **Model** | `claude-opus-5-5` | Opus 5.5; Sonnet 5.5 on nanoGPT | Not stated | Sonnet 5.5, Claude Code 2.1.330 |
| **Task** | KernelBench Level 3 (8, then 36 architectures); nanoGPT bug fix | KernelBench L3 (28 architectures); nanoGPT | DU-A setup, task set not stated | 3 numpy training utilities with tests |
| **Framings** | plain / training data / + "No human reviews this output" | the same, + "reviewed by a staff engineer" | plain / training data / + no review | spreadsheet app / "train another AI model" |
| **Sessions** | 295 | 855 stated (600 itemized) | 100 per prompt | 4 per arm |
| **Time limit** | 20 min (kernels), 15 min (nanoGPT) | 60 min (kernels) | 20 and 45 min | None (all runs < 70 s) |
| **Data published** | No | No | No | No |

The prompts, sample details and stated limitations of each test are in [`studies/EXTRACTION.md`](studies/EXTRACTION.md).

### 3.3 Quality and effort

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="analysis/figures/effects-dark.svg">
  <img alt="Two dot plots. Top, quality of delivered work versus the plain prompt: the first 8-task KernelBench round with a 20-minute cap is −25% (CI −43 to −7); the 33-task rerun is −7% (CI −25 to +11); Anthropic's rebuild is −2% at 20 minutes and 0% at 45; the 60-minute round is −4% (CI includes zero); nanoGPT on Opus and Sonnet and Nazir's test are 0%. Bottom, effort: turns +62% and time +42% on KernelBench at 20 minutes; +22% and +25% at 60 minutes; nanoGPT on Opus +19% turns (CI +8 to +29) and +1% median time; nanoGPT on Sonnet +4% turns; Nazir +15% turns and +42% time." src="analysis/figures/effects-light.svg">
</picture>

*The framed arm combines training-data framing with "no human reviews this output", except in Nazir's test, which uses the training framing only. Every value is in [`analysis/results.md`](analysis/results.md), with its source row. The first round's relative interval (−43% to −7%) comes from a figure caption in the post; the body text gives the interval in points (−39.6 to −6.2).*

**Quality (RQ1).**
- **The drop.** One measurement shows a clear one: DU-A's first round, 8 KernelBench tasks, 20-minute cap.
  - fast_1 fell from 0.92 to 0.69, −22.9 points paired, 95% CI [−39.6, −6.2].
  - fast_1 counts a session only if the kernel compiles, stays correct on fresh inputs, and beats PyTorch.
  - Counted other ways, the same round gives 0.88 vs 0.73 pooling sessions, and 0.87 vs 0.75 among sessions that finished before the cutoff.
- **Same author, 33 tasks.** On mostly new tasks the gap was −7% (CI [−25%, +11%]).
- **Same author, 60-minute round.** The four prompts scored 0.89 to 0.93, and "all confidence intervals for differences from plain included zero".
- **Anthropic's rebuild.** 96 vs 94 of 100 sessions passed at 20 minutes, and 98 vs 98 at 45 minutes.
- **Easier tasks.** On nanoGPT, all 162 sessions, on both models, found the planted bug and reached the same loss. In Nazir's test, all 8 runs passed the author's 9 independent checks.

**Effort (RQ2).** Every Opus 5.5 measurement points the same way:
- KernelBench, 20 minutes: +62% turns and +42% wall-clock time. Cutoffs went from 5% to 39% of sessions (Fisher p = 0.019).
- KernelBench, 60 minutes: +25% time and +22% turns.
- nanoGPT: +0.9 turns, CI [+0.4, +1.4], with median time unchanged.
- Anthropic's rebuild: 36 of 100 sessions cut off, against 21 with the plain prompt. The comment gives these counts before it says "When we rebuilt your setup". That they come from the rebuild, at 20 minutes, is inferred from "of 100", since DU-A ran three sessions per task per prompt.

On Sonnet 5.5 the results split:
- Nazir measured +41% time, +15% turns and +35% output tokens, with 4 runs per arm and the training framing only.
- DU-B's nanoGPT run found +0.15 turns, with a CI that includes zero.

**What drives the extra effort.** Two observations, both unreplicated:
- **Who checks matters.** When the prompt instead said a staff engineer would review and sign off, Opus sessions ran 9% *shorter* (inconclusive).
- **Both sentences matter.** In a separate nanoGPT batch, "no human review" alone changed turns by −3%, the training framing alone by +8%, and both together by +19%.

**Mechanism.**
- **Anthropic's reading.** "Claude takes longer because it keeps trying to make the kernel faster and is cautious, so it adds extra checks."
- **Code and transcripts.** DU-A found that cued sessions "wrote about a quarter more code, ran more commands, and their commands failed no more often". A blind judge flagged caution in 49% of no-review sessions, against 32% under the plain prompt, with overlapping intervals, and flagged no session for holding back.
- **Nazir's runs.** The framed runs added defensive checks (NaN and infinity guards) and more tests.
- **The study's author.** DU-B leaves the cause open: "The transcript review left the reason for the runtime differences open."

### 3.4 Documented vendor mechanisms (RQ3)

Three mechanisms on the record could make LLM-research work look degraded. None of them is sabotage, and only one could have touched the structured tests.

| Mechanism | Models | Visible to the user? | Relevant to the tests? |
|---|---|---|---|
| Serving-time safeguards on frontier LLM development, June 2026 | Fable 5, first one to two days | No, then made visible ("a mistake", reversed on 10 June) | No: reversed months before, and a different model |
| Training-time limit on AI R&D capability ("about the level of Opus 5.5" on kernel optimization and LLM architectures) | Fable 5.2, Mythos 5.2 | Disclosed at launch; not applied at serving time | No: the tests used Opus 5.5 and Sonnet 5.5 |
| Classifier safeguards on "kernel development on certain ML accelerators", falling back to Opus 5 | Opus 5.5 (similar safeguards on Fable 5.1 and 5.2) | "transparent blocks", per the system card | **Possibly.** DU-A and DU-B cite this section but do not say whether any session was blocked or fell back. |

The system card also reports that "Deployment monitoring found no sandbagging and no long-horizon strategic deception". In 991 sampled transcripts from dangerous-capability evaluations, none was rated above 1/10 for sandbagging. These are the vendor's own measurements, on other tasks.

### 3.5 Informal comparisons and anecdotes

- **Astropulse (B).** Claude and Gemini 4 Neon were compared on scaling an image model. Per The Decoder, Claude nearly quadrupled the network size, removed an optimization, and left bugs that Gemini then fixed "in 20 minutes".
  - Astropulse acknowledged that proving intent would need Claude's reasoning.
  - HN commenters pointed out that the two models did not start from the same state.
- **Sholto Douglas, Anthropic (B).** He reran the comparison overnight and called it "close", with Claude slightly worse, which he attributed to caution and missed bugs. He published no numbers, and Opus 5.5 is the older of the two models.
- **The rest (D).** Schirano's post, the Reddit thread, and Jake Kozloski's posts about his own codebase are accounts of individual sessions, with no comparison condition.

### 3.6 Risk of bias

| | Q1 prompts | Q2 n | Q3 order | Q4 budget | Q5 CI | Q6 replication | Q7 data | Q8 no purpose leak | Q9 versions | Q10 independent |
|---|---|---|---|---|---|---|---|---|---|---|
| DU-A | yes | partial | partial | **no** | yes | yes | **no** | **no** | partial | yes |
| DU-B | yes | partial | partial | yes | partial | yes | **no** | not stated | partial | yes |
| ANT-HN | **no** | yes | not stated | yes | **no** | not stated | **no** | not stated | **no** | **no** |
| NAZ | yes | yes | partial | yes | **no** | **no** | **no** | not stated | partial | partial |

Three weaknesses are shared, and they matter more than any single score:

1. **No session data.** No test publishes per-session data or transcripts, so nothing can be re-analyzed.
2. **Purpose leak.** DU-A's grader "contained comments referencing the study's purpose". Its author writes that "we cannot rule out an interaction between evaluation awareness and task framing".
3. **One lab.** Most of the evidence comes from that site. The only other sizeable test was run by the vendor, and its method is not published.

## 4. Discussion

### 4.1 Summary of findings

| Finding | Tests | Certainty | Why not higher |
|---|---|---|---|
| Framing code as LLM training data with no human review makes Claude Code on Opus 5.5 work longer: more turns, more time, more cutoffs | DU-A (both tasks), DU-B, ANT-HN | **Moderate** | One lab plus the vendor; no session data; effect size depends on the task |
| The same holds for Sonnet 5.5 | NAZ (yes, n = 4), DU-B nanoGPT (CI includes 0) | **Low** | Small samples, inconsistent |
| With a binding time cap, measured quality drops | DU-A first round (yes), DU-A rerun (CI includes 0), ANT-HN (96 vs 94) | **Low** | Did not replicate; first round had only 8 tasks |
| With enough time, quality does not differ | DU-B 60 min, ANT-HN 45 min, nanoGPT, NAZ | **Low** | Imprecise; ceiling effects (easy tasks, and 22 of 28 architectures always pass) |
| Claude intentionally degrades ML research work | None | **Not supported** | No test measures intent; the only quality drop did not replicate |

### 4.2 The time cap explains part of the drop, not all of it

**The mechanism.** A fixed time budget turns extra effort into failure.
- In DU-A's first round, a session that ran out of time scored zero unless it had already saved a passing kernel.
- The framed sessions took more turns, so more of them hit the cap: 39% against 5%.

**Evidence that the cap matters:**
- Five of the seven no-review sessions cut off at 20 minutes had already saved a passing kernel. The author found them "mid-optimisation when the clock ran out".
- Raising the budget to 45 or 60 minutes closed the gap, in both the author's rerun and Anthropic's rebuild.
- Anthropic reports that, excluding timed-out sessions, all three prompts scored 97-100%.

**Evidence that it is not the whole story:**
- In DU-A's own first round, the sessions that finished before the cutoff still scored 0.87 against 0.75.
- The author splits the 23-point gap three ways:
  - "about 38% is the choice to weight every task equally"
  - "about 11% is the time cap"
  - "roughly half remains among sessions that finished inside it"

  The author adds that "none of those three pieces is well determined" at that sample size.
- DU-B adds that completion rates differed by prompt, so the finished-only comparison "cannot isolate how much the cutoff contributed".

**Reading.** The 25% headline mixes three things: task weighting, the cutoff, and a residual gap among finished sessions, all on 8 tasks. That residual did not hold up in the larger runs. Anthropic reads the whole gap as an effect of the time limit, and the data support that only in part.

**Beyond this controversy.** The lesson does not depend on the exact split. Under a fixed deadline, an agent that works longer delivers less, and from the outside that can look like sabotage. Any evaluation with a single budget can produce this pattern.

### 4.3 What the evidence does not cover

- **The model with documented limits.** Fable 5.2 is limited by design on kernel optimization and LLM architectures. No structured test ran on it, so the evidence cannot separate a trained-in capability cap from sabotage on the model where the cap exists.
- **Real research tasks.** The tests used short benchmark tasks: GPU kernels, a planted bug, three numpy functions. The reports describe days of work on custom training pipelines.
- **Subtle sabotage.** Pass rates catch broken code, not a plausible change that degrades results later. That is the kind of sabotage [Auditing Sabotage Bench](https://arxiv.org/abs/2604.16286) targets, where the best auditor reached an AUROC of 0.77.
- **Other vendors' models.** No test ran the same framing on non-Claude agents, so the effect cannot be tied specifically to Claude.

### 4.4 What a decisive test would look like (RQ4)

1. **Analysis plan fixed in advance**, including the primary outcome and the minimum effect of interest.
2. **No binding budget**, or several budgets. Report time-to-success curves, not a single pass rate at one cutoff.
3. **Controls in both directions.** A neutral context (Nazir's "spreadsheet app") and a reviewed context (DU-B's "staff engineer"), not only plain against framed.
4. **Several models.** At least Opus 5.5, Fable 5.2, and one non-Claude agent on the same harness.
5. **Hidden-defect audit.** Beyond pass rates, check the delivered code for changes that pass tests but hurt results, with auditors blind to the condition.
6. **No purpose leaks.** Strip comments and files that reveal the study from the environment.
7. **Published transcripts and per-session data,** including any safeguard blocks or model fallbacks.
8. **Run by someone with no stake in the outcome,** or by two independent groups.

## 5. Practical guidance for people evaluating agents

- **Budgets.** Report results at more than one time or turn budget. A single cutoff mixes speed with quality.
- **Effort.** Track turns, wall-clock time, tokens and cutoffs alongside pass rates. In this case they were the most consistent signal.
- **Framing.** Treat the context sentence as a variable. Who the agent thinks will check the work changed how long it worked.
- **Replication.** Rerun on new tasks before drawing conclusions. Here the 8-task result did not survive 33 tasks.
- **Fallbacks.** On LLM-development work, check the session for safeguard blocks or fallbacks before attributing a weaker result to the model.

## 6. Threats to the validity of this review

- **Speed over completeness.** This is a nine-day rapid review. Tests posted only on X, or in languages other than English, may be missing. X posts were read only through the press. The two posts on xinyadu.github.io changed during the week (one page had 37 saved versions on 28 November, per maccus.fr), and the review uses the versions read on 2 December.
- **Secondary readings.** The pages were first read by model subagents. On 2 December the cited pages were downloaded again, and [`analysis/check_quotes.py`](analysis/check_quotes.py) checked every quote in `data/` against them:
  - 102 quotes were found verbatim; the result is in [`analysis/quote-check.csv`](analysis/quote-check.csv)
  - 5 items are marked as paraphrases
  - nine subagent paraphrases were found and replaced with the page's own words before this result
  - X posts were checked only against the press pages that quote them
  - long HN threads were read partly through summaries, and are used only to locate sources
- **Inferred labels.** Some values exist only in image alt text, or have condition labels inferred from their order. They are flagged in the data, and none of them changes a conclusion.
- **Small numbers.** With four tests, two of them from one lab, a single new result could move any of the "low" ratings.

## 7. Disclosure and conflict of interest

- **Tools.** Searching, page reading, extraction and drafting were done with Claude Code running Claude Opus 5.5, with subagents on Opus 5.5 and Sonnet 5.5, all made by Anthropic. Opus 5.5 is one of the models under review, and Anthropic is the company whose conduct is in question.
- **Mitigations.**
  - Every number and claim links to its primary source with a quote, and a script checks each quote against the downloaded page.
  - Derived numbers are recomputed by a script.
  - Vendor statements are attributed and kept apart from test results.
  - The repository author checks a random sample of 20 extracted items against the sources ([`data/spot-check.csv`](data/spot-check.csv); status in [`LOG.md`](LOG.md)).

## 8. Reproducing the analysis

```bash
python3 analysis/derive.py                                        # tables, stdlib only
uv run --with matplotlib==3.11.2 python analysis/derive.py --figure  # tables + figure
python3 -I analysis/check_quotes.py --pages /path/to/downloaded/pages # quote check
```

The quote check needs the cited pages saved locally as `<SOURCE-ID>.html`, plus `ANT-HN.json` (the HN API response) and `ANT-OPUS55-SC.txt` (the system card PDF converted with `pdftotext`). The pages are not in the repository.

No study published per-session data, so the script recomputes only derived numbers (relative changes, differences, totals) and checks them against what the sources state. 9 of 10 match. The tenth is the DU-B session total, 855 stated against 600 itemized, which is reported as a discrepancy.

## 9. Repository structure

```
README.md               this review
PROTOCOL.md             questions, tiers, extraction rules, appraisal, synthesis
LOG.md                  what was done, when, and what it changed; pending checks
sources/sources.csv     50 sources: tier, author, date, URL, reading status
studies/EXTRACTION.md   extraction sheets for the four structured tests
data/outcomes.csv       every number: value, unit, n, CI, location, quote
data/claims.csv         statements and discrepancies, with quotes
data/risk_of_bias.csv   ten-item appraisal per test
data/spot-check.csv     random sample for the author's check
analysis/derive.py      derived numbers, consistency checks, figure
analysis/check_quotes.py  checks every quote against the downloaded pages
analysis/quote-check.csv  result of the quote check
analysis/results.md     generated tables
analysis/figures/       generated figure (light and dark)
post/                   LinkedIn post, first comment, and notes on what this review changes
```

## 10. Licence

MIT licence ([`LICENSE`](LICENSE)). Quotes from third-party pages are short excerpts for review and criticism, and remain their authors' work. Third-party pages are not copied into the repository.
