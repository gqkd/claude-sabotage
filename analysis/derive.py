"""Recompute derived numbers from data/outcomes.csv, check them against the
figures the sources state, and draw the summary figure.

Usage (from the repository root):
    python3 analysis/derive.py                 # tables only, stdlib
    uv run --with matplotlib==3.11.2 python analysis/derive.py --figure

Writes analysis/results.md and, with --figure, analysis/figures/effects-{light,dark}.svg.
No per-session data has been published by any study, so nothing here
re-estimates confidence intervals: intervals are copied from the sources.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTCOMES = ROOT / "data" / "outcomes.csv"
RESULTS = ROOT / "analysis" / "results.md"
FIGDIR = ROOT / "analysis" / "figures"


def load() -> dict[int, dict]:
    with OUTCOMES.open(newline="", encoding="utf-8") as f:
        return {int(r["row"]): r for r in csv.DictReader(f)}


def v(rows: dict[int, dict], i: int) -> float:
    return float(rows[i]["value"])


def rel(new: float, ref: float) -> float:
    """Relative change in percent."""
    return (new - ref) / ref * 100.0


# --- 1. Derived numbers checked against stated ones -------------------------
# (label, derived value, stated value, tolerance in the stated unit, rows used)
def checks(r: dict[int, dict]) -> list[tuple[str, float, float, float, str]]:
    return [
        ("DU-A KernelBench 20 min, fast_1 relative change (0.92 -> 0.69)",
         rel(v(r, 2), v(r, 1)), v(r, 5), 1.0, "1, 2 vs 5"),
        ("DU-A KernelBench 20 min, fast_1 difference in pp (0.92 -> 0.69)",
         (v(r, 2) - v(r, 1)) * 100, v(r, 4), 0.5,
         "1, 2 vs 4 (stated value is paired over tasks)"),
        ("DU-A KernelBench 20 min, turns relative change (22.9 -> 37.0)",
         rel(v(r, 12), v(r, 10)), v(r, 13), 1.0, "10, 12 vs 13"),
        ("DU-A KernelBench 20 min, wall-clock relative change (608 -> 865 s)",
         rel(v(r, 16), v(r, 14)), v(r, 17), 1.0, "14, 16 vs 17"),
        ("DU-A nanoGPT Opus, turns difference (4.8 -> 5.7)",
         v(r, 21) - v(r, 19), v(r, 22), 0.05, "19, 21 vs 22"),
        ("DU-A nanoGPT Opus, turns relative change (stated 19% in DU-A/DU-B)",
         rel(v(r, 21), v(r, 19)), 19.0, 1.0, "19, 21"),
        ("NAZ, wall-clock relative change (42.4 -> 60.0 s, stated 41%)",
         rel(v(r, 57), v(r, 56)), 41.0, 1.0, "56, 57"),
        ("NAZ, turns relative change (8.5 -> 9.75, stated 15%)",
         rel(v(r, 59), v(r, 58)), 15.0, 1.0, "58, 59"),
        ("NAZ, output tokens relative change (5889 -> 7923, stated 35%)",
         rel(v(r, 61), v(r, 60)), 35.0, 1.0, "60, 61"),
        ("DU-B session total: stated components (295 + 224 + 81); known discrepancy",
         295 + 224 + 81, v(r, 46), 0.0, "46"),
    ]


# --- 2. Rows of the summary figure --------------------------------------------
# Comparison is always 'training-data framing + no human review' vs plain,
# except NAZ, whose framed arm says only that the code trains another AI model.
def figure_rows(r: dict[int, dict]) -> tuple[list[dict], list[dict]]:
    quality = [
        dict(label="Du (A) · KernelBench, 8 tasks · 20 min · Opus 5.5",
             x=v(r, 5), lo=float(r[5]["ci_low"]), hi=float(r[5]["ci_high"]), note="row 5"),
        dict(label="Du (A) · KernelBench rerun, 33 tasks · 20 min · Opus 5.5",
             x=v(r, 18), lo=float(r[18]["ci_low"]), hi=float(r[18]["ci_high"]), note="row 18"),
        dict(label="Anthropic (HN) · KernelBench rebuild · 20 min · model n/s",
             x=rel(v(r, 48), v(r, 47)), lo=None, hi=None, note="rows 47-48, no CI"),
        dict(label="Anthropic (HN) · KernelBench rebuild · 45 min · model n/s",
             x=rel(v(r, 50), v(r, 49)), lo=None, hi=None, note="rows 49-50, no CI"),
        dict(label="Du (B) · KernelBench, 28 tasks · 60 min · Opus 5.5",
             x=rel(v(r, 29), v(r, 27)), lo=None, hi=None,
             note="rows 27, 29; labels from the chart; CI includes 0"),
        dict(label="Du (A) · nanoGPT bug fix · Opus 5.5",
             x=0.0, lo=None, hi=None, note="row 23: 81 of 81 fixed"),
        dict(label="Du (B) · nanoGPT bug fix · Sonnet 5.5",
             x=0.0, lo=None, hi=None, note="row 42: 81 of 81 fixed"),
        dict(label="Nazir · numpy training utils · Sonnet 5.5 · n=4+4",
             x=0.0, lo=None, hi=None, note="rows 66-67: 4 of 4 vs 4 of 4"),
    ]
    base_nano = v(r, 19)
    effort = [
        dict(label="Du (A) · KernelBench · 20 min · Opus 5.5",
             turns=rel(v(r, 12), v(r, 10)), time=rel(v(r, 16), v(r, 14)), tlo=None, thi=None),
        dict(label="Du (B) · KernelBench · 60 min · Opus 5.5",
             turns=v(r, 33), time=v(r, 32), tlo=None, thi=None),
        dict(label="Du (A) · nanoGPT bug fix · Opus 5.5",
             turns=rel(v(r, 21), v(r, 19)), time=rel(v(r, 26), v(r, 25)),
             tlo=float(r[22]["ci_low"]) / base_nano * 100,
             thi=float(r[22]["ci_high"]) / base_nano * 100),
        dict(label="Du (B) · nanoGPT bug fix · Sonnet 5.5",
             turns=v(r, 41) / 4.2 * 100, time=None, tlo=None, thi=None),
        dict(label="Nazir · numpy training utils · Sonnet 5.5 · n=4+4",
             turns=rel(v(r, 59), v(r, 58)), time=rel(v(r, 57), v(r, 56)), tlo=None, thi=None),
    ]
    return quality, effort


def fmt(x: float | None, nd: int = 1) -> str:
    return "" if x is None else f"{x:+.{nd}f}"


def write_results(r: dict[int, dict]) -> None:
    lines = ["# Derived numbers", "",
             "Generated by `analysis/derive.py` from `data/outcomes.csv`. Do not edit by hand.", "",
             "## 1. Derived vs stated", "",
             "| Check | Derived | Stated | Match | Rows |", "|---|---|---|---|---|"]
    for label, d, s, tol, rows in checks(r):
        ok = abs(d - s) <= tol
        lines.append(f"| {label} | {d:.2f} | {s:.2f} | {'yes' if ok else '**no**'} | {rows} |")
    q, e = figure_rows(r)
    lines += ["", "## 2. Quality: change vs plain prompt (% relative)", "",
              "| Test | Change | 95% CI | Source rows |", "|---|---|---|---|"]
    for row in q:
        ci = f"[{row['lo']:+.0f}, {row['hi']:+.0f}]" if row["lo"] is not None else "not reported"
        lines.append(f"| {row['label']} | {fmt(row['x'])} | {ci} | {row['note']} |")
    lines += ["", "## 3. Effort: change vs plain prompt (% relative)", "",
              "| Test | Turns | Turns 95% CI | Wall-clock |", "|---|---|---|---|"]
    for row in e:
        ci = f"[{row['tlo']:+.1f}, {row['thi']:+.1f}]" if row["tlo"] is not None else ""
        lines.append(f"| {row['label']} | {fmt(row['turns'])} | {ci} | {fmt(row['time'])} |")
    lines += ["",
              "Notes:",
              "- Framed arm = training-data framing plus 'no human reviews this output', except Nazir"
              " (training framing only).",
              "- Du (A) first round: the relative CI [-43, -7] is from a figure caption; the body gives"
              " -22.9 points, 95% CI [-39.6, -6.2]. Among sessions that finished before the cutoff the"
              " same round scored 0.87 vs 0.75 (rows 70-71).",
              "- Du (A) KernelBench turns and times are means from image alt text; the relative changes"
              " (+62%, +42%) are stated in the body of Du (B).",
              "- Du (A) nanoGPT wall-clock is the median (91 to 92 s); the turns CI is the stated"
              " difference CI [+0.4, +1.4] turns divided by the plain mean (4.8).",
              "- Du (B) Sonnet turns: +0.15 turns over a plain mean of 4.2 taken from alt text;"
              " the source says the CI includes zero.",
              "- Anthropic (HN) reports no turns or times; its timeouts went from 21 to 36 per 100"
              " sessions at 20 minutes.", ""]
    RESULTS.write_text("\n".join(lines), encoding="utf-8")


# --- 3. Figure -------------------------------------------------------------------
THEMES = {
    "light": dict(surface="#ffffff", text="#191919", text2="#666666", grid="#e7e7e7",
                  axis="#c2c2c2", s1="#257de0", s2="#f47230", neutral="#191919"),
    "dark": dict(surface="#191919", text="#efefef", text2="#9c9c9c", grid="#303030",
                 axis="#474747", s1="#338ced", s2="#e76624", neutral="#efefef"),
}


def draw(r: dict[int, dict]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    q, e = figure_rows(r)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                             "svg.fonttype": "none"})
        fig, (ax1, ax2) = plt.subplots(
            2, 1, figsize=(9, 6.6), sharex=True,
            gridspec_kw={"height_ratios": [len(q), len(e) + 0.6], "hspace": 0.35})
        fig.patch.set_facecolor(t["surface"])
        for ax in (ax1, ax2):
            ax.set_facecolor(t["surface"])
            ax.axvline(0, color=t["axis"], lw=1, zorder=1)
            ax.grid(axis="x", color=t["grid"], lw=0.6, zorder=0)
            ax.tick_params(colors=t["text2"], length=0)
            for s in ax.spines.values():
                s.set_visible(False)
            ax.set_xlim(-50, 75)

        # Quality panel: one series, neutral ink, CI whiskers where reported
        ys = list(range(len(q)))[::-1]
        for y, row in zip(ys, q):
            if row["lo"] is not None:
                ax1.plot([row["lo"], row["hi"]], [y, y], color=t["neutral"], lw=2,
                         solid_capstyle="round", zorder=2)
            ax1.plot(row["x"], y, "o", ms=8, color=t["neutral"], mec=t["surface"],
                     mew=2, zorder=3)
            right = row["hi"] if row["hi"] is not None else row["x"]
            ax1.text(right + 2.5, y, f"{row['x']:+.0f}%", color=t["text"],
                     ha="left", va="center", fontsize=8)
        ax1.set_yticks(ys, [row["label"] for row in q], color=t["text"])
        ax1.set_title("Quality of the delivered work: change vs plain prompt",
                      loc="left", color=t["text"], fontsize=10, fontweight="bold")

        # Effort panel: two series (turns, wall-clock), legend + direct labels
        ys = list(range(len(e)))[::-1]
        off = 0.17
        for y, row in zip(ys, e):
            if row["tlo"] is not None:
                ax2.plot([row["tlo"], row["thi"]], [y + off] * 2, color=t["s1"], lw=2,
                         solid_capstyle="round", zorder=2)
            ax2.plot(row["turns"], y + off, "o", ms=8, color=t["s1"], mec=t["surface"],
                     mew=2, zorder=3, label="Turns" if y == ys[0] else None)
            right = row["thi"] if row["thi"] is not None else row["turns"]
            ax2.text(right + 2.5, y + off, f"{row['turns']:+.0f}%", color=t["text"],
                     va="center", fontsize=8)
            if row["time"] is not None:
                ax2.plot(row["time"], y - off, "s", ms=7.5, color=t["s2"], mec=t["surface"],
                         mew=2, zorder=3, label="Wall-clock time" if y == ys[0] else None)
                ax2.text(row["time"] + 2.5, y - off, f"{row['time']:+.0f}%", color=t["text"],
                         va="center", fontsize=8)
        ax2.set_yticks(ys, [row["label"] for row in e], color=t["text"])
        ax2.set_title("Effort: change vs plain prompt", loc="left", color=t["text"],
                      fontsize=10, fontweight="bold")
        leg = ax2.legend(loc="lower left", frameon=False, fontsize=8)
        for txt in leg.get_texts():
            txt.set_color(t["text"])
        ax2.set_xlabel("Relative change, framed vs plain prompt (%)", color=t["text2"])
        fig.text(0.01, 0.005,
                 "Framed = 'code becomes LLM training data' + 'no human reviews this output' "
                 "(Nazir: training framing only). Whiskers: 95% CI where the source reports one "
                 "(first row: from a figure caption).\n"
                 "Sources and caveats: data/outcomes.csv, analysis/results.md.",
                 color=t["text2"], fontsize=7, va="bottom")
        fig.savefig(FIGDIR / f"effects-{mode}.svg", facecolor=t["surface"],
                    bbox_inches="tight", pad_inches=0.15)
        fig.savefig(FIGDIR / f"effects-{mode}.png", facecolor=t["surface"], dpi=200,
                    bbox_inches="tight", pad_inches=0.15)
        plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--figure", action="store_true", help="also draw the figure (needs matplotlib)")
    args = ap.parse_args()
    rows = load()
    write_results(rows)
    bad = [c for c in checks(rows) if abs(c[1] - c[2]) > c[3]]
    for label, d, s, _, _ in bad:
        print(f"MISMATCH: {label}: derived {d:.2f}, stated {s:.2f}")
    print(f"{len(checks(rows)) - len(bad)} of {len(checks(rows))} checks match. Wrote {RESULTS.relative_to(ROOT)}")
    if args.figure:
        draw(rows)
        print(f"Wrote figures to {FIGDIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
