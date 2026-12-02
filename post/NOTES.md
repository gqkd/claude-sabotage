# What the review changes in the LinkedIn post

The post and first comment in this folder were written before the review. Below, each sentence is checked against what the review found. Nothing in the post is wrong enough to require a correction. One sentence attributes the extra effort to "nobody would check" more than the data allow (see below), and three or four additions would make it more complete.

## Sentences that hold

| Post | Check | Source |
|---|---|---|
| "On November 24, Pietro Schirano posted on X ..." | Post ID decodes to 2026-11-24 23:28 UTC. Quote matches Gizmodo. | SCHIRANO, GIZMODO |
| "With a normal prompt, it solved 92% of the tasks ... it solved 69%" | fast_1 0.92 vs 0.69, task-averaged. fast_1 counts a session only if the kernel compiles, stays correct and beats PyTorch, so "solved" is a fair plain-language reading. | outcomes rows 1-2 |
| "ran out of its 20 minutes far more often (39% of sessions vs 5%)" | Body text of DU-A, on the 8-task set; Fisher p = 0.019. | rows 6-7 |
| "On a larger set of tasks, the difference became small enough to be chance." | −7%, 95% CI [−25%, +11%], on 33 paired tasks. True, but the interval still allows a drop of about 21 points (README 3.4). | row 18 |
| "With one hour instead of 20 minutes, every version scored about the same, between 89% and 93%." | DU-B: "0.93, 0.91, 0.89 and 0.91"; all CIs include zero. The chart confirms the labels (plain 0.93, both sentences 0.89). | rows 27-31 |
| Arbus on overcaution, Fable 5 in June, Fable 5.2 | Quotes match OfficeChai and Gizmodo. Fortune confirms the June timing (release June 9, safeguards made visible June 10). | C05-C09, C20 |
| "Neither applies to Du's test, which used Opus 5.5." | True for the two items named. See addition 3. | |

## Points to be aware of

- **"Xinya Du ran ..."** Neither post names an author, and the BibTeX entry has no author field. The attribution rests on three things:
  - the site is Xinya Du's
  - The Decoder names Xinya Du (UT Dallas)
  - on Hacker News, Edwin Arbus thanks "@xinya16" for the setup

  This is reasonable. If you want zero risk, write "a study posted by Xinya Du (UT Dallas)".
- **"when told nobody would check, Claude still worked about 25% longer".** The +25% (DU-B, 60 minutes) is for the prompt with *both* sentences: training data *and* no human review. With the training sentence alone the change was +7%, and the no-review sentence alone was never run on kernels. The one time it was run alone (nanoGPT, separate batch) it changed turns by −3%. So the sentence attributes the effect to "nobody would check", which the data do not support. A precise version: "when told the code would train a model and nobody would check it, Claude still worked about 25% longer."
- **"how you describe a task changes how long Claude works on it".** This holds as written. Do not narrow it to "telling it nobody will check" (README 3.5).
- **Arbus's role.** TechCrunch calls him "a member of Anthropic's communications team", Gizmodo "Anthropic spokesperson". "Edwin Arbus of Anthropic" is safe.

## Suggested additions, in order of value

1. **Anthropic's own rebuild of the test.** On Hacker News (comment 50681871), Arbus reported 100 sessions per prompt:
   - at 20 minutes, 96 vs 94 out of 100 passed
   - at 45 minutes, 98 vs 98
   - 36 vs 21 sessions cut off by the limit

   No method or data were published, and it was run by the vendor. One sentence, clearly attributed, fits the post's argument. For example: "Anthropic says it rebuilt the setup with 100 runs per prompt and found 96 vs 94 at 20 minutes and 98 vs 98 at 45 minutes, without publishing the method."
2. **An independent small replication on another model.** Tahir Nazir ran 4 vs 4 runs on Sonnet 5.5 with the training framing only. The framed runs took 41% longer and every run passed all checks. It is too small to weigh much, but it is the only test outside that site and Anthropic.
3. **Opus 5.5's own safeguards.** The Opus 5.5 system card (§1.5) describes classifier safeguards on "kernel development on certain ML accelerators", with transparent fallback to Opus 5. The posts on xinyadu.github.io cite that section but do not say whether any session was blocked. This changes nothing in the conclusion, but "Neither applies" could invite that objection in the comments.

4. **(Optional) How the evidence spread.** The study's author posted on X that the larger rerun had shrunk the gap at 14:22 UTC on 28 November. Three hours later, Amjad Masad posted "the data is in and it looks really bad". Every article found that covered the study after the rerun was public also reported the rerun. Only one reported what happened with more time (README 3.8).

## First comment

- **Reddit link:** still not opened directly (pending in `LOG.md`).
- **Links to consider adding:**
  - Anthropic's rebuild: https://news.ycombinator.com/item?id=50681871
  - Nazir's test: https://www.its-tahir.com/blog/claude-code-sabotage-test
  - Fortune on June: https://fortune.com/2026/06/10/anthropic-accu-claude-fable-5-limits-capabilities-ai-researchers-developers/
  - this repository, once it is public
