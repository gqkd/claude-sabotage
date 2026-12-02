"""Check that every quote in data/outcomes.csv and data/claims.csv appears
verbatim in the page it is attributed to.

The pages are not part of the repository (third-party content). Download them
into a folder of your choice, one file per source ID, named <ID>.html, <ID>.txt
or <ID>.json (the HN API response), then run from the repository root:

    python3 -I analysis/check_quotes.py --pages /path/to/pages

The text of an HTML page includes image alt text, title attributes and
figure captions, because several numbers appear only there. Matching ignores
case, whitespace, typographic quotes and dash variants; a quote containing
"..." is checked fragment by fragment. Writes analysis/quote-check.csv.

Quotes that start with "(chart" are values read from a chart image with no
text equivalent; they are reported as "chart reading" and must be checked by
eye (they are listed in data/spot-check.csv). For outcomes rows whose location
reads "via <ID>", the page <ID> is also searched. Quotes in data/coverage.csv
are checked against the page of the article they were coded from.
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Which pages a row's quote may come from.
STUDY_PAGES = {"DU-A": ["DU-A", "DU-B"], "DU-B": ["DU-B", "DU-A"], "NAZ": ["NAZ"], "ANT-HN": ["ANT-HN"]}


class Text(HTMLParser):
    # Not "svg": some pages close an inline <svg> with a second <svg>, which
    # would leave the rest of the page skipped. Icons carry no text anyway.
    SKIP = {"script", "style", "noscript"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        for k, v in attrs:
            if k in ("alt", "title", "aria-label") and v:
                self.parts.append(f" {v} ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def norm(s: str) -> str:
    s = html.unescape(s)
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "−": "-",
                 "–": "-", "—": "-", " ": " ", " ": " ", "​": ""}.items():
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r" ([,.;:!?)])", r"\1", s)          # "Du , a" from tag boundaries
    s = re.sub(r"\( ", "(", s)
    return s.strip().lower()


def load_pages(folder: Path) -> dict[str, str]:
    pages = {}
    for p in folder.iterdir():
        raw = p.read_text(encoding="utf-8", errors="replace")
        if p.suffix == ".html":
            t = Text()
            t.feed(raw)
            pages[p.stem] = norm(" ".join(t.parts))
        elif p.suffix == ".json":
            d = json.loads(raw)
            pages[p.stem] = norm(re.sub(r"<[^>]+>", " ", d.get("text", "")))
        elif p.suffix == ".txt":
            pages[p.stem] = norm(raw)
    return pages


def fragments(quote: str) -> list[str]:
    q = re.sub(r"\[[^\]]*\]", "...", quote)            # editorial insertions like [AI]
    parts = re.split(r"\.\.\.|…", q)
    return [norm(x).strip(" .,;:'\"") for x in parts if len(norm(x).strip(" .,;:'\"")) >= 4]


def check(quote: str, candidates: list[str], pages: dict[str, str]) -> tuple[str, str]:
    if not quote.strip():
        return "no quote", ""
    if quote.startswith("(paraphrase") or quote.startswith("(summary"):
        return "paraphrase", ""
    if quote.startswith("(chart"):
        return "chart reading", ""
    avail = [c for c in candidates if c in pages]
    if not avail:
        return "page not fetched", ""
    frs = fragments(quote)
    for c in avail:
        if all(f in pages[c] for f in frs):
            return "found", c
    return "NOT FOUND", ",".join(avail)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", required=True, type=Path)
    pages = load_pages(ap.parse_args().pages)
    out = []
    with (ROOT / "data" / "outcomes.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cands = STUDY_PAGES.get(r["study"], [r["study"]]) + re.findall(r"via ([A-Z][A-Z0-9-]+)", r["location"])
            st, where = check(r["quote"], cands, pages)
            out.append(["outcomes.csv", r["row"], r["study"], st, where, r["quote"][:90]])
    with (ROOT / "data" / "claims.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cands = [x.strip() for x in re.split(r"[,/]", r["source"] + "," + r["via"]) if x.strip()]
            cands += [s for c in list(cands) for s in STUDY_PAGES.get(c, [])]
            st, where = check(r["quote"], cands, pages)
            out.append(["claims.csv", r["id"], r["source"], st, where, r["quote"][:90]])
    cov = ROOT / "data" / "coverage.csv"
    if cov.exists():
        with cov.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                for col in [c for c in r if c.startswith("quote_")]:
                    if r[col].strip():
                        st, where = check(r[col], [r["id"]], pages)
                        out.append(["coverage.csv", f"{r['id']}:{col}", r["id"], st, where, r[col][:90]])
    dest = ROOT / "analysis" / "quote-check.csv"
    with dest.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "row", "source", "status", "found_in_or_tried", "quote_start"])
        w.writerows(out)
    from collections import Counter
    print(Counter(o[3] for o in out))
    for o in out:
        if o[3] == "NOT FOUND":
            print("NOT FOUND:", o[0], o[1], o[2], "|", o[5])


if __name__ == "__main__":
    main()
