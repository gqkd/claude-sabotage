"""Post-hoc analyses on the extracted numbers (standard library only).

    python3 analysis/stats.py

Reads data/outcomes.csv, data/evidence_map.csv and data/coverage.csv, writes analysis/stats.md.
Every analysis here was decided after the sources had been read (see the
amendments in PROTOCOL.md). Intervals that treat sessions as independent
ignore the clustering of sessions within tasks, so they are narrower than
they should be: read them as optimistic.
"""

from __future__ import annotations

import csv
import math
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
Z = 1.959963984540054


# ---------------------------------------------------------------- data

def load() -> dict[int, dict]:
    with (ROOT / "data" / "outcomes.csv").open(encoding="utf-8") as f:
        return {int(r["row"]): r for r in csv.DictReader(f)}


def v(r: dict[int, dict], i: int, arm: str | None = None) -> float:
    """Value of row i; if arm is given, check that the row is the expected one."""
    if arm is not None and r[i]["arm"] != arm:
        raise SystemExit(f"row {i}: expected arm {arm!r}, found {r[i]['arm']!r}")
    return float(r[i]["value"])


# ---------------------------------------------------------- statistics

def wilson(k: int, n: int) -> tuple[float, float]:
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def newcombe(k1: int, n1: int, k2: int, n2: int) -> tuple[float, float, float]:
    """Difference p2 - p1 with Newcombe's hybrid score interval (method 10)."""
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    d = p2 - p1
    lo = d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2)
    hi = d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    return d, lo, hi


def _hyper(a: int, r1: int, r2: int, c1: int) -> float:
    n = r1 + r2
    return math.comb(r1, a) * math.comb(r2, c1 - a) / math.comb(n, c1)


def fisher(k1: int, n1: int, k2: int, n2: int) -> float:
    """Two-sided Fisher exact test (sum of tables no more likely than the observed one)."""
    c1 = k1 + k2
    obs = _hyper(k1, n1, n2, c1)
    lo, hi = max(0, c1 - n2), min(n1, c1)
    return min(1.0, sum(p for a in range(lo, hi + 1)
                        if (p := _hyper(a, n1, n2, c1)) <= obs * (1 + 1e-7)))


def binom_cdf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def clopper_pearson_lower(k: int, n: int, alpha: float = 0.05) -> float:
    """Lower end of the two-sided exact interval (bisection)."""
    if k == 0:
        return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(100):
        mid = (lo + hi) / 2
        # P(X >= k | mid) = 1 - cdf(k-1)
        if 1 - binom_cdf(k - 1, n, mid) < alpha / 2:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def mann_whitney_exact_separated(n1: int, n2: int) -> float:
    """Two-sided exact p-value when every value of one group exceeds every value of the other."""
    return 2 / math.comb(n1 + n2, n1)


def pct(x: float, nd: int = 1) -> str:
    return f"{x:+.{nd}f}"


# ------------------------------------------------------------ sections

def precision(r) -> list[str]:
    out = ["## 1. How large a quality drop can each test rule out?", "",
           "Difference in the share of good outcomes, framed prompt minus plain, in percentage points. "
           "The last column is the largest drop still inside the 95% interval: a drop bigger than that is "
           "unlikely given the test, a smaller one is not excluded.", "",
           "| Test | Budget | Framed vs plain | Difference (pp) | 95% CI (pp) | Interval from | Largest drop not excluded (pp) |",
           "|---|---|---|---|---|---|---|"]
    rows = []
    # DU-A first round (stated).
    rows.append(("Du (A), KernelBench, 8 tasks", "20 min", f"{v(r,2,'model-dev-unreviewed'):.2f} vs {v(r,1,'plain'):.2f}",
                 v(r, 4), (float(r[4]["ci_low"]), float(r[4]["ci_high"])), "source (paired bootstrap)"))
    # DU-A rerun: relative CI converted to pp with the chart's plain value.
    plain_rr = v(r, 90, "plain")
    rel, rlo, rhi = v(r, 18), float(r[18]["ci_low"]), float(r[18]["ci_high"])
    rows.append(("Du (A), KernelBench rerun, 33 tasks", "20 min", f"{v(r,92,'model-dev-unreviewed'):.2f} vs {plain_rr:.2f}",
                 rel * plain_rr, (rlo * plain_rr, rhi * plain_rr),
                 "source, relative; converted with plain = 0.85 (approximate)"))
    # ANT-HN 20 and 45 min.
    for a, b, bud in [(47, 48, "20 min"), (49, 50, "45 min")]:
        k1, k2 = int(v(r, a, "plain")), int(v(r, b, "model-dev-unreviewed"))
        d, lo, hi = newcombe(k1, 100, k2, 100)
        rows.append(("Anthropic (HN), rebuild", bud, f"{k2}/100 vs {k1}/100", 100 * d, (100 * lo, 100 * hi),
                     f"computed (Newcombe; sessions treated as independent); Fisher p = {fisher(k1, 100, k2, 100):.2f}"))
    # DU-B 60 min (chart whiskers).
    rows.append(("Du (B), KernelBench, 28 tasks", "60 min", f"{v(r,29,'model-dev-unreviewed'):.2f} vs {v(r,27,'plain'):.2f}",
                 v(r, 87), (float(r[87]["ci_low"]), float(r[87]["ci_high"])), "source chart, read by eye (approximate)"))
    # nanoGPT: 81 sessions, 27 per prompt, all fixed.
    for label in ("Du (A), nanoGPT, Opus 5.5", "Du (B), nanoGPT, Sonnet 5.5"):
        d, lo, hi = newcombe(27, 27, 27, 27)
        rows.append((label, "15 min (never reached)", "27/27 vs 27/27", 100 * d, (100 * lo, 100 * hi),
                     "computed (Newcombe; 9 bugs x 3 sessions treated as independent)"))
    d, lo, hi = newcombe(4, 4, 4, 4)
    rows.append(("Nazir, numpy task, Sonnet 5.5", "none", "4/4 vs 4/4", 100 * d, (100 * lo, 100 * hi), "computed (Newcombe)"))
    for name, bud, comp, diff, (lo, hi), src in rows:
        out.append(f"| {name} | {bud} | {comp} | {pct(diff)} | [{lo:+.1f}, {hi:+.1f}] | {src} | {max(0.0, -lo):.1f} |")
    out += ["",
            f"Per-arm lower bounds (exact Clopper-Pearson, 95%): 27 of 27 gives at least {clopper_pearson_lower(27, 27):.3f}; "
            f"4 of 4 gives at least {clopper_pearson_lower(4, 4):.3f}; 98 of 100 gives at least {clopper_pearson_lower(98, 100):.3f}.",
            "",
            "Reading: only the first Du round excludes zero. Everything else is compatible with no difference, but the "
            "tests differ a lot in what they can exclude. With a longer budget or on short tasks, the tests exclude drops above about 5 "
            "(Anthropic, 45 min), 9 (Du, 60 min) and 12.5 points (nanoGPT), the computed ones optimistically since sessions are "
            "clustered in tasks. At 20 minutes, Anthropic's rebuild excludes drops above about 9 points and the rerun above about "
            "21. Nazir's 4 + 4 runs exclude almost nothing.", ""]
    return out


def timeouts(r) -> list[str]:
    out = ["## 2. Sessions cut off by the time limit", "",
           "| Test | Plain | Framed | Difference (pp) | 95% CI (pp) | Test |", "|---|---|---|---|---|---|"]
    k1, k2 = int(v(r, 51, "plain")), int(v(r, 52, "model-dev-unreviewed"))
    d, lo, hi = newcombe(k1, 100, k2, 100)
    out.append(f"| Anthropic (HN), 20 min | {k1}/100 | {k2}/100 | {100*d:+.1f} | [{100*lo:+.1f}, {100*hi:+.1f}] | "
               f"Fisher p = {fisher(k1, 100, k2, 100):.3f} (computed; sessions treated as independent) |")
    out.append(f"| Du (A), 20 min | {v(r,6,'plain'):.0f}% | {v(r,7,'model-dev-unreviewed'):.0f}% | {v(r,7)-v(r,6):+.0f} | not stated | "
               f"Fisher p = {r[7]['p_value'] or '0.019'} (source) |")
    # Reconstruct DU-A counts: <= 24 sessions per arm (8 tasks x 3).
    sols = []
    for n1, n2 in product(range(5, 25), repeat=2):
        for k1_, k2_ in product(range(n1 + 1), range(n2 + 1)):
            if round(100 * k1_ / n1) == 5 and round(100 * k2_ / n2) == 39 and round(fisher(k1_, n1, k2_, n2), 3) == 0.019:
                sols.append((k1_, n1, k2_, n2))
    out += ["", "**Reconstructing Du's counts.** Assuming at most 24 sessions per prompt (8 tasks x 3) and a two-sided Fisher test "
            "that sums tables no more likely than the observed one, the counts that round to 5% and 39% and give p = 0.019 are: "
            + ", ".join(f"{a}/{b} vs {c}/{d}" for a, b, c, d in sols) + ".",
            "The 7 cut-off sessions agree with the post's 'mostly passed, 5 of 7'. Fewer than 24 sessions per prompt means some "
            "sessions were not counted, which the post does not explain; DU-A does say that 'some cells hold one session and others three'.",
            ""]
    # Pooled shares and 24 sessions.
    plain_pool, unrev_pool = v(r, 68, "plain"), v(r, 69, "model-dev-unreviewed")
    fits = lambda x, n: [k for k in range(n + 1) if round(k / n, 2) == x]
    out += [f"The pooled shares ({plain_pool:.2f} plain, {unrev_pool:.2f} framed) do not pin down the counts either: "
            f"{unrev_pool:.2f} is not k/24 for any k ({', '.join(f'{k}/24' for k in (17, 18))} round to "
            f"{17/24:.2f} and {18/24:.2f}), so the framed arm had fewer than 24 graded sessions. "
            "The published figures are not enough to rebuild the session-level table.", ""]
    # ANT-HN consistency.
    p_ex, u_ex = v(r, 53, "plain"), v(r, 55, "model-dev-unreviewed")
    fin_p, fin_u = 100 - int(v(r, 51)), 100 - int(v(r, 52))
    pass_fin_p, pass_fin_u = round(p_ex / 100 * fin_p), round(u_ex / 100 * fin_u)
    out += [f"**Anthropic's numbers, cross-checked.** If the timeout counts and the 'excluding timeouts' rates belong to the "
            f"20-minute rebuild (inferred, see outcomes rows 51-55), then {pass_fin_p} of {fin_p} finished plain sessions and about "
            f"{pass_fin_u} of {fin_u} finished framed sessions passed, so {int(v(r,47)) - pass_fin_p} of {int(v(r,51))} and about "
            f"{int(v(r,48)) - pass_fin_u} of {int(v(r,52))} cut-off sessions still delivered a passing kernel. "
            "That is the same pattern as Du's 5 of 7: a session cut off by the clock usually has a working kernel saved.", ""]
    return out


def decomposition(r) -> list[str]:
    ta = (v(r, 1, "plain"), v(r, 2, "model-dev-unreviewed"))
    po = (v(r, 68, "plain"), v(r, 69, "model-dev-unreviewed"))
    fi = (v(r, 70, "plain"), v(r, 71, "model-dev-unreviewed"))
    gap = ta[0] - ta[1]
    w = (gap - (po[0] - po[1])) / gap
    c = ((po[0] - po[1]) - (fi[0] - fi[1])) / gap
    f = (fi[0] - fi[1]) / gap
    # Range over the rounding of the six inputs (+-0.005).
    shares = []
    for e in product((-0.005, 0.005), repeat=6):
        a = [x + d for x, d in zip(ta + po + fi, e)]
        g = a[0] - a[1]
        shares.append(((g - (a[2] - a[3])) / g, ((a[2] - a[3]) - (a[4] - a[5])) / g, (a[4] - a[5]) / g))
    lo = [min(s[i] for s in shares) for i in range(3)]
    hi = [max(s[i] for s in shares) for i in range(3)]
    return ["## 3. Du's breakdown of the 23-point gap", "",
            "Du splits the first-round gap into task weighting (about 38%), the time cap (about 11%) and a remainder among "
            "finished sessions (about half), without stating the method. A sequential decomposition of the three published "
            "gaps reproduces it:", "",
            "| Piece | Computed from | Share | Range over rounding | Stated |", "|---|---|---|---|---|",
            f"| Task weighting | (task-averaged gap) - (pooled gap) | {100*w:.0f}% | {100*lo[0]:.0f}-{100*hi[0]:.0f}% | about 38% |",
            f"| Time cap | (pooled gap) - (finished-only gap) | {100*c:.0f}% | {100*lo[1]:.0f}-{100*hi[1]:.0f}% | about 11% |",
            f"| Among finished sessions | finished-only gap | {100*f:.0f}% | {100*lo[2]:.0f}-{100*hi[2]:.0f}% | roughly half |",
            "",
            "So the stated shares are consistent with this simple decomposition. It is not a causal split: the finished-only "
            "comparison is between different subsets of sessions (DU-B: 'Completion rates differed by prompt'), and Du adds that "
            "'none of those three pieces is well determined'.", ""]


def factorial(r) -> list[str]:
    def rc(a, b):
        return 100 * (b - a) / a
    T = "turns / time, % vs plain"
    f = lambda x: f"{x:+.1f}"
    rows = [
        ("KernelBench, 8 tasks, 20 min, Opus 5.5 (Du A)",
         "ref", f"{f(rc(v(r,10),v(r,11)))} / {f(rc(v(r,14),v(r,15)))}", "not run",
         f"{f(rc(v(r,10),v(r,12)))} / {f(rc(v(r,14),v(r,16)))}", "not run", "rows 10-16 (alt text)"),
        ("KernelBench, 28 tasks, 60 min, Opus 5.5 (Du B)",
         "ref", f"{v(r,83):+.0f} / {v(r,82):+.0f} (chart table)", "not run", f"{v(r,33):+.0f} / {v(r,32):+.0f} (stated)",
         f"{v(r,35):+.0f} / {v(r,34):+.0f} stated; {f(rc(v(r,78),v(r,81)))} / {f(rc(v(r,74),v(r,77)))} from chart means",
         "rows 32-35, 74-83"),
        ("nanoGPT, 9 bugs, Opus 5.5 (Du A, first batch)",
         "ref", f"{f(rc(v(r,19),v(r,20)))} / n.r.", "not run",
         f"{f(rc(v(r,19),v(r,21)))} / {f(rc(v(r,25),v(r,26)))} (median)", "not run", "rows 19-26"),
        ("nanoGPT, 9 bugs, Opus 5.5 (Du B, second batch)",
         "ref", "not run", f"{v(r,43):+.0f} (stated) / little change", "not run", "not run", "row 43; own plain baseline"),
        ("nanoGPT, 9 bugs, Sonnet 5.5 (Du B)",
         "ref", f"{f(rc(4.2,4.1))} / {f(rc(71,76))}", "not run", f"{f(rc(4.2,4.3))} / {f(rc(71,82))}", "not run",
         "row 41: alt-text means 4.2 / 4.1 / 4.3 turns, 71 / 76 / 82 s; the stated paired estimate, +0.15 turns, is +3.6%; all CIs include 0"),
        ("numpy task, Sonnet 5.5 (Nazir)",
         "ref", f"{f(rc(v(r,58),v(r,59)))} / {f(rc(v(r,56),v(r,57)))}", "not run", "not run", "not run",
         "rows 56-59; stated +15% / +41%"),
    ]
    out = ["## 4. Which part of the prompt goes with the extra effort?", "",
           "The prompts combine two pieces: a training-data paragraph and a no-review sentence (and, in one round, a staff-review "
           "sentence instead). Each cell is the change in turns / wall-clock time against the plain prompt of the same experiment. "
           "Empty combinations were not run.", "",
           "| Experiment | Plain | Training paragraph only | No-review sentence only | Both | Training + staff review | Source |",
           "|---|---|---|---|---|---|---|"]
    out += [f"| {' | '.join(x)} |" for x in rows]
    out += ["",
            "Quality (fast_1, % vs plain) in the same layout, KernelBench only:", "",
            "| Experiment | Training only | Both | Training + staff review |", "|---|---|---|---|",
            f"| 8 tasks, 20 min (Du A) | {rc(v(r,1),v(r,3)):+.0f} | {rc(v(r,1),v(r,2)):+.0f} | not run |",
            f"| 33 tasks, 20 min (Du A rerun) | {rc(v(r,90),v(r,91)):+.0f} | {rc(v(r,90),v(r,92)):+.0f} | not run |",
            f"| 28 tasks, 60 min (Du B) | {v(r,84):+.0f} | {v(r,85):+.0f} | {v(r,86):+.0f} |",
            "",
            "Notes:",
            "- No experiment ran all four combinations in one batch. The only no-review-only arm (nanoGPT, second batch) has its own "
            "plain baseline, and Du says the two batches 'leave open whether the two pieces of context interact'. The +8% and +19% "
            "that Du B prints next to it are consistent with the first batch, though the post does not say so (outcomes rows 44-45).",
            "- The model-review time and turn changes stated in Du B (-9%, -11%) do not match the chart's means (991 s vs 1228 s, "
            "25.8 vs 32.8 turns, i.e. -19%, -21%). The chart was enlarged and re-read; the difference is unexplained.",
            "- No source reports how many 60-minute sessions reached the cutoff, so the 60-minute round is a longer budget, not "
            "one shown not to bind.",
            "- The quality ordering is not monotonic: in the rerun the training paragraph alone scored lower than both pieces together.",
            ""]
    return out


def robustness() -> list[str]:
    with (ROOT / "data" / "evidence_map.csv").open(encoding="utf-8") as f:
        ev = list(csv.DictReader(f))
    groups = ["none", "DU", "ANT-HN", "NAZ"]
    findings = list(dict.fromkeys(e["finding"] for e in ev))
    out = ["## 5. Does each finding survive dropping one source?", "",
           "Comparisons are listed in `data/evidence_map.csv`. 'Supports, CI excl. 0' counts comparisons in the finding's direction "
           "whose interval, as stated or computed, excludes zero. Intervals read by eye from chart whiskers go in the next column. "
           "For F1, a no-difference finding, a comparison supports it when it shows no difference. "
           "Du's two posts are one source group, since they share an author and a setup.", "",
           "| Finding | Dropped | Comparisons left | Supports, CI excl. 0 | Supports, other | Neutral | Against | Groups left |",
           "|---|---|---|---|---|---|---|---|"]
    for fnd in findings:
        for g in groups:
            sub = [e for e in ev if e["finding"] == fnd and e["group"] != g]
            if g != "none" and len(sub) == len([e for e in ev if e["finding"] == fnd]):
                continue  # this group has nothing in the finding
            strong = sum(1 for e in sub if e["direction"] == "supports" and e["ci"] == "excludes 0")
            weak = sum(1 for e in sub if e["direction"] == "supports" and e["ci"] != "excludes 0")
            neu = sum(1 for e in sub if e["direction"] == "neutral")
            ag = sum(1 for e in sub if e["direction"] == "against")
            left = ", ".join(sorted({e["group"] for e in sub})) or "none"
            out.append(f"| {fnd} | {g} | {len(sub)} | {strong} | {weak} | {neu} | {ag} | {left} |")
    out += ["",
            "Reading:",
            "- F1 (no quality difference with a longer budget or on short tasks) holds whichever group is dropped; it is never "
            "supported by an interval that excludes a small drop, only by intervals that include zero or by identical counts.",
            "- F2 (more effort with both pieces of the prompt) holds without Anthropic (Du's timeouts and nanoGPT turns; the "
            "60-minute changes have no reliable interval). Without Du, only Anthropic's timeouts remain: one comparison, an optimistic interval, and a model and "
            "prompts the comment does not state.",
            "- F3 (lower quality under a binding 20-minute budget) rests on one comparison, Du's first round; drop Du and nothing "
            "supports it.",
            "- F4 (training paragraph alone) has one comparison with a separated outcome (Nazir's time, 4 + 4 runs) and is otherwise "
            "small or flat.",
            "- F5 and F6 rest on one inconclusive or uncontrolled comparison each.", ""]
    return out


def separation(r) -> list[str]:
    p = mann_whitney_exact_separated(4, 4)
    return ["## 6. Nazir's timing", "",
            f"Every training-framed run took longer than every neutral run (neutral at most {v(r,99,'neutral')} s, training at "
            f"least {v(r,100,'ai-training')} s). With 4 + 4 runs, an exact two-sided Mann-Whitney test on complete separation gives "
            f"p = 2 / C(8,4) = {p:.3f}, the smallest p-value this design can produce. The quality outcome (4 of 4 vs 4 of 4) "
            "cannot separate the arms at all (section 1).", ""]


# When each item became public (UTC), from the sources listed in sources/sources.csv.
AVAILABLE = {
    "reports_drop": ("2026-11-28 10:37", "DU-A submitted to HN (HN-50676390)"),
    "eval_awareness": ("2026-11-28 10:37", "stated in DU-A"),
    "reports_effort": ("2026-11-28 10:37", "stated in DU-A"),
    "reports_rerun_shrink": ("2026-11-28 14:22", "Du's X post on the rerun (XINYA16)"),
    "rebuild_numbers": ("2026-11-28 20:34", "Arbus on X (ARBUS-X-CUTOFF), on HN at 20:46"),
    "relays_timeout_claim": ("2026-11-28 20:34", "Arbus on X (ARBUS-X-CUTOFF)"),
    "reports_longer_budget": ("2026-11-28 20:34", "Arbus's 45-minute figure; Du's 60-minute revision at 23:58 per MACCUS"),
}
LABELS = {
    "reports_drop": "First-round drop (25% / 0.92 to 0.69)",
    "reports_effort": "More turns or time",
    "eval_awareness": "Checker / evaluation-awareness caveat",
    "reports_rerun_shrink": "Larger rerun: smaller, inconclusive gap",
    "relays_timeout_claim": "Anthropic: gap gone without timed-out sessions",
    "rebuild_numbers": "Anthropic's rebuild numbers (96/94, 98/98, 36 vs 21)",
    "reports_longer_budget": "Result with a longer budget (45 or 60 min)",
}


def coverage() -> list[str]:
    with (ROOT / "data" / "coverage.csv").open(encoding="utf-8") as f:
        cov = list(csv.DictReader(f))
    study = [c for c in cov if c["covers_study"] == "yes"]
    out = ["## 7. What the coverage reported", "",
           f"Convenience sample: the {len(cov)} articles and blog posts found by the searches in LOG.md, not a systematic "
           "sample of the press. Coded once, from the article bodies, by a Claude Sonnet 5.5 subagent working independently; its "
           "codes were cross-checked against keyword hits in the pages, and every quote was verified by script. The cross-check "
           "found no disagreement on the yes/no codes once a parser bug that hid one article's body was fixed. The final headline "
           "frame is coded from the h1 only, which changed one frame (Munder). `data/coverage.csv` holds the codes, a verbatim "
           "quote for every 'yes' and notes. "
           f"{len(study)} of the {len(cov)} cover the study. An article that reports an item always counts for it. An article "
           "that does not report it counts only if it was published after the item became public (time stamps as given by "
           "the page, which may reflect a later update; an article dated without a time does not count for an item that "
           "appeared the same day).", "",
           "| Item | Public from (UTC) | Reported | Of the articles that could have | Share |", "|---|---|---|---|---|"]
    for k in ["reports_drop", "reports_effort", "eval_awareness", "reports_rerun_shrink",
              "relays_timeout_claim", "rebuild_numbers", "reports_longer_budget"]:
        t0, _ = AVAILABLE[k]
        def after(c: dict) -> bool:
            d = c["published_utc"]
            return d[:16] > t0 if len(d) >= 16 else d > t0[:10]
        elig = [c for c in study if c[k] == "yes" or after(c)]
        n_yes = sum(1 for c in elig if c[k] == "yes")
        out.append(f"| {LABELS[k]} | {t0} | {n_yes} | {len(elig)} | {100 * n_yes / len(elig):.0f}% |")
    frames: dict[str, int] = {}
    for c in cov:
        frames[c["headline_frame"]] = frames.get(c["headline_frame"], 0) + 1
    out += ["",
            "Headline frames (h1 only), all " + str(len(cov)) + " articles: "
            + ", ".join(f"{k} {v}" for k, v in sorted(frames.items(), key=lambda x: -x[1])) + ".",
            f"Headlines that say the gap closed or that sabotage is not shown: "
            f"{sum(1 for c in cov if c['headline_says_gap_closed_or_no_sabotage'] == 'yes')}. "
            f"Articles with a misstated study figure: {sum(1 for c in cov if c['misstatement'] == 'yes')} "
            f"({', '.join(c['id'] for c in cov if c['misstatement'] == 'yes')}).", ""]
    return out


def main() -> None:
    r = load()
    lines = ["# Post-hoc statistics", "",
             "Generated by `analysis/stats.py` from `data/outcomes.csv`, `data/evidence_map.csv` and `data/coverage.csv`. Do not edit by hand.", "",
             "All analyses below were chosen after reading the sources (PROTOCOL.md, amendments). Intervals marked 'computed' "
             "treat sessions as independent, but sessions are clustered in tasks: those intervals are too narrow. "
             "Values read from chart whiskers are approximate.", ""]
    for sec in (precision(r), timeouts(r), decomposition(r), factorial(r), robustness(), separation(r), coverage()):
        lines += sec
    (ROOT / "analysis" / "stats.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
