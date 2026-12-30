#!/usr/bin/env python3
"""Render the generated tables and the charts of this repository from data/audit.json, and check them.

data/audit.json holds every figure the generated tables and charts show, once, each with where it comes
from (docs/MAINTAINING.md). Every region this script writes is delimited by a pair of fixed markers:

    <!-- generated:NAME:start -->
    ...anything here is replaced...
    <!-- generated:NAME:end -->

`render.py` with no arguments rewrites every such region of README.md, docs/STATUS.md and
docs/HUMAN_REVIEW.md, and draws each chart of docs/charts/ twice, NAME-light.svg and NAME-dark.svg, shown
through a <picture> element. Before writing anything it checks the figures themselves: a figure marked
counted is counted again from the errata list or diff named in its `from`, a sum or difference is
recomputed; if one disagrees, nothing is written. For copied sources written as "PAGE.md, description", the check
looks for the number anywhere outside generated regions on that page. It does not verify its meaning or the
cited section. If the number is not there, nothing is written.

`render.py --check` writes nothing and exits 1 if a figure disagrees with what it is counted or summed
from, or if any generated region or chart on disk is not what the data gives, so a count edited by hand
inside a generated region, or a data file nobody re-rendered, fails. The workflow runs it on every push
and pull request.

Prose outside the markers is hand-written and never touched; nothing checks figures written in it. The
sentences, labels and headers taken from data/audit.json have each number written as {name}, the name of a
figure; a number written straight into them is refused, so every count in a generated table comes
from the figures. Markers are matched as fixed strings, and a marker that is missing, repeated, unknown, on
the wrong page or inside another region stops the run. The errata lists and files are only read, never written. Standard
library only.

Usage: python3 tools/render.py [--check] [--root DIR]
       python3 tools/render.py --selftest   plants each kind of fault in a scratch copy and checks the result
       python3 tools/render.py --version
Exit codes: 0 rendered, or no difference (--check), or the self-test passed · 1 a difference (or a
self-test failure) · 2 a usage, data or marker error: nothing was written.
"""

from __future__ import annotations

import argparse
import contextlib
import difflib
import io
import json
import re
import shutil
import sys
import tempfile
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import charts  # noqa: E402

VERSION = "1.3.0"

REPO = Path(__file__).resolve().parent.parent
DATA = "data/audit.json"
CHARTS_DIR = "docs/charts"

START_PREFIX = "<!-- generated:"
START_SUFFIX = ":start -->"
END_SUFFIX = ":end -->"

KINDS = ("counted", "sum", "difference", "copied")
STATES = {"done": "✅", "partial": "🟡", "not started": "⬜", "not applicable": "—"}
STATE_LEGEND = "✅ done · 🟡 partial / in progress · ⬜ not started · — not applicable"

PLACEHOLDER = re.compile(r"\{([a-z0-9_]+)\}")
# A number in a cell's text that is not a figure: not part of a word (vol1), a proposition (✱4·42), an
# ebook number (#78050) or an ordinal (2nd). Link destinations, code, page references, the number of one entry
# (entry 108), a number in a name (tier-2) and the year after a volume's number, as in **I** (1910), are
# removed before this is applied. A number after a dash counts: it may be the upper end of an interval.
BARE_NUMBER = re.compile(r"(?<![\w✱#·.,/])\d+(?!\d|st\b|nd\b|rd\b|th\b)")


class DataError(Exception):
    """A data, template or marker problem that must stop the run."""


# --------------------------------------------------------------------------
# reading the errata files: what a counted figure is counted from
# --------------------------------------------------------------------------


def read(root: Path, rel: str) -> str:
    path = root / rel
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError as exc:
        raise DataError(f"missing file a figure is counted from: {rel}") from exc


def section(text: str, number: str, rel: str) -> list[str]:
    """The lines of the section headed `## {number}.`, up to the next heading of that level."""
    lines = text.split("\n")
    starts = [i for i, s in enumerate(lines) if s.startswith(f"## {number}. ")]
    if len(starts) != 1:
        raise DataError(f"{rel}: {len(starts)} sections headed '## {number}. ', want exactly 1")
    out = []
    for s in lines[starts[0] + 1:]:
        if s.startswith("## "):
            break
        out.append(s)
    return out


def table_rows(lines: list[str]) -> list[list[str]]:
    """The body rows of every table in the lines, as lists of cells; header and divider rows are left out."""
    rows = []
    for i, s in enumerate(lines):
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if i + 1 < len(lines) and lines[i + 1].startswith("|") and \
                all(re.fullmatch(r":?-+:?", c.strip()) for c in lines[i + 1].strip().strip("|").split("|")):
            continue
        rows.append(cells)
    return rows


def fenced(lines: list[str]) -> list[str]:
    out, inside = [], False
    for s in lines:
        if s.startswith("```"):
            inside = not inside
            continue
        if inside:
            out.append(s)
    return out


def numbered(found: list[int], what: str) -> int:
    if found != list(range(1, len(found) + 1)):
        raise DataError(f"{what} are not numbered 1 to {len(found)} in order")
    return len(found)


def vol1_status(root: Path) -> list[tuple[bool, str]]:
    """(was in the earlier draft report, status word) for each row of errata/vol1.md section 1. The word of an entry
    that was sent although its question showed another place is "misplaced"; of one held or removed after such a
    picture, "held misplaced" or "removed misplaced"."""
    rel = "errata/vol1.md"
    out = []
    for cells in table_rows(section(read(root, rel), "1", rel)):
        if len(cells) != 6:
            raise DataError(f"{rel} section 1: a row with {len(cells)} cells, want 6: {cells}")
        status = cells[5]
        word = next((w for w in ("confirmed", "misplaced", "held", "removed") if status.startswith(w)), None)
        if word is None:
            raise DataError(f"{rel} section 1: a status this script does not know: {status!r}")
        if "misplaced picture" in status and word != "misplaced":
            word += " misplaced"
        if word == "confirmed misplaced":
            raise DataError(f"{rel} section 1: a status that says both confirmed and misplaced: {status!r}")
        out.append((cells[1] != "—", word))
    return out


SHOWN = ("docs/HUMAN_REVIEW.md", "## Items shown at another place")
SHOWN_HEADER = ["Check", "Place in question", "What the picture showed", "What was answered",
                "The print, by our AI-assisted reading", "What follows"]


def sample_misplaced(root: Path, volume: str) -> int:
    """The rows for a volume's sample, in the table of items shown at another place, that are left out of the score."""
    rel, heading = SHOWN
    lines = read(root, rel).split("\n")
    starts = [i for i, s in enumerate(lines) if [c.strip() for c in s.strip("|").split("|")] == SHOWN_HEADER]
    if lines.count(heading) != 1 or len(starts) != 1 or starts[0] < lines.index(heading):
        raise DataError(f"{rel}: want one section {heading!r} with one table headed {' | '.join(SHOWN_HEADER)}")
    end = next((i for i in range(starts[0], len(lines)) if not lines[i].startswith("|")), len(lines))
    rows = table_rows(lines[starts[0]:end])
    unknown = [c for c in rows if len(c) != 6 or c[0] not in ("report check", "sample, Vol I", "sample, Vol II", "sample, Vol III")]
    if unknown:
        raise DataError(f"{rel}: a row of that table this script does not know: {unknown[0]}")
    return sum(1 for c in rows if c[0] == f"sample, {volume}" and c[5].startswith("left out of the score"))


def vol1_report(root: Path) -> int:
    rel = "errata/vol1.md"
    found = [int(m[1]) for s in fenced(section(read(root, rel), "2", rel))
             if (m := re.match(r"(\d+)\. [*✱]", s))]
    return numbered(found, f"{rel} section 2: the report's entries")


def vol1_lean_replay(root: Path) -> int:
    rel = "errata/vol1.md"
    return sum(1 for s in section(read(root, rel), "4", rel) if re.match(r"- \*\*[*✱]", s))


def vol1_followup(root: Path) -> int:
    rel = "errata/vol1.md"
    found = [int(m[1]) for s in fenced(section(read(root, rel), "5", rel)) if (m := re.match(r"N(\d+)\. ", s))]
    return numbered(found, f"{rel} section 5: the entries N1, N2 and so on")


ADDED = "errata/vol1-additions/README.md"
ADDED_KINDS = ("Published corrections", "Transcription differences")


def vol1_added(root: Path, *kinds: str) -> int:
    """The entries of errata/vol1-additions/README.md under the sections named. All the page's entries together
    must continue the report's numbers without a gap or a repeat, and every one must be under a section of
    ADDED_KINDS."""
    found: dict[str, list[int]] = {}
    heading, inside = "", False
    for s in read(root, ADDED).split("\n"):
        if s.startswith("```"):
            inside = not inside
        elif inside and (m := re.match(r"(\d+)\. \S", s)):
            found.setdefault(heading, []).append(int(m[1]))
        elif not inside and s.startswith("## "):
            heading = s[3:].split(" (")[0]
    if set(found) != set(ADDED_KINDS):
        raise DataError(f"{ADDED}: entries under the sections {sorted(found)}, want {sorted(ADDED_KINDS)}")
    every = sorted(n for numbers in found.values() for n in numbers)
    first = vol1_report(root) + 1
    if every != list(range(first, first + len(every))):
        raise DataError(f"{ADDED}: its entries are not numbered {first} to {first + len(every) - 1}, each once")
    return sum(len(found[k]) for k in kinds)


def vol1_published(root: Path, column: str) -> int:
    """The sum of one column of the table of published errata on that page; a cell begins with its count."""
    lines = read(root, ADDED).split("\n")
    header = ["List", "Corrections", "In full", "In part", "Not at all"]
    starts = [i for i, s in enumerate(lines) if [c.strip() for c in s.strip("|").split("|")] == header]
    if len(starts) != 1:
        raise DataError(f"{ADDED}: {len(starts)} tables headed {' | '.join(header)}, want exactly 1")
    end = next((i for i in range(starts[0], len(lines)) if not lines[i].startswith("|")), len(lines))
    total = 0
    for cells in table_rows(lines[starts[0]:end]):
        m = re.match(r"\d+", cells[header.index(column)])
        if m is None:
            raise DataError(f"{ADDED}: a cell of the column {column!r} does not begin with a count: {cells}")
        total += int(m[0])
    return total


def diff_added(root: Path) -> int:
    rel = "errata/vol1-source-changes.diff"
    return sum(1 for s in read(root, rel).split("\n") if s.startswith("+") and not s.startswith("+++"))


def vol2_rows(root: Path, number: str) -> list[list[str]]:
    rel = "errata/vol2.md"
    return table_rows(section(read(root, rel), number, rel))


def vol2_spans(root: Path) -> list[list[str]]:
    rows = [c for c in vol2_rows(root, "3") if re.fullmatch(r"\d+", c[0])]
    numbered([int(c[0]) for c in rows], "errata/vol2.md section 3: the rows")
    return rows


COUNTERS = {
    "vol1_draft_entries": lambda r: len(vol1_status(r)),
    "vol1_draft_report_entries": lambda r: sum(1 for was, _ in vol1_status(r) if was),
    "vol1_held_back": lambda r: sum(1 for was, _ in vol1_status(r) if not was),
    "vol1_confirmed": lambda r: sum(1 for _, w in vol1_status(r) if w == "confirmed"),
    "vol1_confirmed_from_draft_report": lambda r: sum(1 for was, w in vol1_status(r) if was and w == "confirmed"),
    "vol1_confirmed_from_held_back": lambda r: sum(1 for was, w in vol1_status(r) if not was and w == "confirmed"),
    "vol1_sent_misplaced": lambda r: sum(1 for _, w in vol1_status(r) if w == "misplaced"),
    "vol1_out_misplaced": lambda r: sum(1 for _, w in vol1_status(r) if w.endswith(" misplaced")),
    "vol1_held": lambda r: sum(1 for _, w in vol1_status(r) if w.startswith("held")),
    "vol1_held_misplaced": lambda r: sum(1 for _, w in vol1_status(r) if w == "held misplaced"),
    "vol1_removed": lambda r: sum(1 for _, w in vol1_status(r) if w.startswith("removed")),
    "vol1_sample_misplaced": lambda r: sample_misplaced(r, "Vol I"),
    "vol2_sample_misplaced": lambda r: sample_misplaced(r, "Vol II"),
    "vol3_sample_misplaced": lambda r: sample_misplaced(r, "Vol III"),
    "vol1_lean_replay": vol1_lean_replay,
    "vol1_followup_new": vol1_followup,
    "vol1_final_report": vol1_report,
    "vol1_source_changed_lines": diff_added,
    "vol1_added": lambda r: vol1_added(r, *ADDED_KINDS),
    "vol1_added_published": lambda r: vol1_added(r, ADDED_KINDS[0]),
    "vol1_added_transcription": lambda r: vol1_added(r, ADDED_KINDS[1]),
    "vol1_published_corrections": lambda r: vol1_published(r, "Corrections"),
    "vol1_published_in_full": lambda r: vol1_published(r, "In full"),
    "vol1_published_in_part": lambda r: vol1_published(r, "In part"),
    "vol1_published_not_at_all": lambda r: vol1_published(r, "Not at all"),
    "vol2_unapplied_errata": lambda r: sum(1 for s in section(read(r, "errata/vol2.md"), "1", "errata/vol2.md")
                                           if re.match(r"\d+\. \*\*p\. ", s)),
    "vol2_errata_page_candidates": lambda r: sum(1 for c in vol2_rows(r, "2") if re.fullmatch(r"S\d+", c[0])),
    "vol2_spans": lambda r: len(vol2_spans(r)),
    "vol2_span_pages": lambda r: len({c[1] for c in vol2_spans(r)}),
    "vol2_artefacts": lambda r: sum(1 for c in vol2_rows(r, "4") if re.fullmatch(r"\d+", c[0])),
    "vol2_followup_rejected": lambda r: sum(1 for c in vol2_rows(r, "5") if re.fullmatch(r"\d+", c[0])),
}


# --------------------------------------------------------------------------
# the data file
# --------------------------------------------------------------------------


def load(root: Path) -> dict:
    path = root / DATA
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise DataError(f"missing data file: {DATA}") from exc
    except json.JSONDecodeError as exc:
        raise DataError(f"{DATA}: invalid JSON: {exc}") from exc


def templates(data: dict) -> list[tuple[str, str]]:
    """Every text of a generated cell, with where it is in the data file."""
    out = [(f"{key} header", header) for key in ("readme_status", "status_table")
           for header in data[key]["headers"]]
    for i, row in enumerate(data["readme_status"]["rows"]):
        out += [(f"readme_status row {i + 1}", t) for t in row]
    out += [(f"readme_summary item {i + 1}", t) for i, t in enumerate(data["readme_summary"])]
    out.append(("readme_precision", data["readme_precision"]))
    for i, row in enumerate(data["status_table"]["rows"]):
        out.append((f"status_table row {i + 1} label", row["label"]))
        out += [(f"status_table row {i + 1}", c["text"]) for c in row["cells"]]
    for row in data["precision"]:
        out.append(("precision volume", row["volume"]))
        out += [(f"precision {row['volume']}", row["population"]), (f"precision {row['volume']}", row["expected"])]
    for row in data["lists"]:
        out += [(f"lists {row['volume']}", row["volume"]), (f"lists {row['volume']}", row["list"])]
    return out


def lint(where: str, text: str) -> None:
    t = PLACEHOLDER.sub("", text)
    if "{" in t or "}" in t:
        raise DataError(f"{DATA} {where}: a brace that is not a {{figure_name}}: {text!r}")
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"`[^`]*`", "", t)
    t = re.sub(r"\bpp?\.\s*[0-9ivxlc]+(?:[–-][0-9ivxlc]+)?", "", t)
    t = re.sub(r"\bentry \d+\b", "", t)
    t = re.sub(r"\b[a-z]+-\d+\b", "", t)
    t = re.sub(r"\*\*(?:I|II|III)\*\* \(1[89]\d\d\)", "", t)
    m = BARE_NUMBER.search(t)
    if m:
        raise DataError(f"{DATA} {where}: the number {m.group()!r} is written into the text; add it to "
                        "figures and write {its_name}, so that every count in a generated table is a figure")


def validate(data: dict) -> dict[str, int]:
    """Check the data file's shape; return the figures' values. Raises DataError."""
    for key in ("meta", "figures", "readme_summary", "readme_status", "readme_precision", "status_table", "precision", "lists"):
        if key not in data:
            raise DataError(f"{DATA} has no {key!r}")
    figures = data["figures"]
    vals = {}
    for name, f in figures.items():
        if not re.fullmatch(r"[a-z0-9_]+", name):
            raise DataError(f"{DATA}: figure name {name!r} is not lower case, digits and underscores")
        if not isinstance(f.get("value"), int) or isinstance(f.get("value"), bool) or f["value"] < 0:
            raise DataError(f"{DATA}: figure {name} has no whole, non-negative value")
        if f.get("kind") not in KINDS:
            raise DataError(f"{DATA}: figure {name} has kind {f.get('kind')!r}, want one of {', '.join(KINDS)}")
        if not f.get("what"):
            raise DataError(f"{DATA}: figure {name} does not say what it is (what)")
        if f["kind"] in ("counted", "copied") and not f.get("from"):
            raise DataError(f"{DATA}: figure {name} is {f['kind']} but does not say from where (from)")
        if f["kind"] == "counted" and name not in COUNTERS:
            raise DataError(f"{DATA}: figure {name} is counted, but tools/render.py has no counter for it")
        if f["kind"] in ("sum", "difference") and len(f.get("of") or []) < 2:
            raise DataError(f"{DATA}: figure {name} is a {f['kind']} of fewer than two figures")
        vals[name] = f["value"]
    for name in COUNTERS:
        if figures.get(name, {}).get("kind") != "counted":
            raise DataError(f"{DATA}: tools/render.py counts {name}, but the data file has no counted figure of "
                            "that name")
    used = {name for name, f in figures.items() if f["kind"] == "counted"}
    for name, f in figures.items():
        for other in (f.get("of") or []) + (f.get("check_sum_of") or []):
            if other not in vals:
                raise DataError(f"{DATA}: figure {name} names an unknown figure {other!r}")
            used.add(other)
    for where, text in templates(data):
        lint(where, text)
        for ref in PLACEHOLDER.findall(text):
            if ref not in vals:
                raise DataError(f"{DATA} {where}: unknown figure {{{ref}}}")
            used.add(ref)
    for row in data["precision"]:
        for key in ("rows", "scored", "precision", "low", "high"):
            if row.get(key) not in vals:
                raise DataError(f"{DATA} precision {row['volume']}: {key} names no figure ({row.get(key)!r})")
            used.add(row[key])
        for key in ("scored", "precision", "low", "high"):
            ref = row.get("counting_all", {}).get(key)
            if ref not in vals:
                raise DataError(f"{DATA} precision {row['volume']}: counting_all {key} names no figure ({ref!r})")
            used.add(ref)
    for row in data["lists"]:
        names = [row["rows"], *row["parts"].values()]
        for ref in names:
            if ref not in vals:
                raise DataError(f"{DATA} lists {row['volume']}, {row['list']}: unknown figure {ref!r}")
        unknown = set(row["parts"]) - set(charts.PART_KEYS)
        if unknown:
            raise DataError(f"{DATA} lists {row['list']!r}: unknown part(s) {sorted(unknown)}; known: "
                            + ", ".join(charts.PART_KEYS))
        used.update(names)
    unused = sorted(set(vals) - used)
    if unused:
        raise DataError(f"{DATA}: figures that no table, chart or check uses: {', '.join(unused)}")
    for row in data["status_table"]["rows"]:
        for c in row["cells"]:
            if c.get("state") not in STATES:
                raise DataError(f"{DATA} status_table {row['label']!r}: state {c.get('state')!r}, want one of "
                                + ", ".join(STATES))
        if len(row["cells"]) + 1 != len(data["status_table"]["headers"]):
            raise DataError(f"{DATA} status_table {row['label']!r}: {len(row['cells'])} cells for "
                            f"{len(data['status_table']['headers']) - 1} stage columns")
    return vals


def hand_written(root: Path, rel: str) -> str:
    """A page without its generated regions."""
    out, inside = [], False
    for s in read(root, rel).split("\n"):
        if marker_name(s, START_SUFFIX) is not None:
            inside = True
        elif marker_name(s, END_SUFFIX) is not None:
            inside = False
        elif not inside:
            out.append(s)
    return "\n".join(out)


def check_figures(root: Path, data: dict, vals: dict[str, int]) -> list[str]:
    """Each figure against what it is counted, summed or copied from; returns the differences."""
    out = []
    pages = {}
    for name, f in data["figures"].items():
        v = f["value"]
        if f["kind"] == "counted":
            got = COUNTERS[name](root)
            if got != v:
                out.append(f"{name} is {v} in {DATA}, but {f['from']} gives {got}")
        elif f["kind"] == "copied" and f["from"].split(", ")[0].endswith(".md"):
            page = f["from"].split(", ")[0]
            text = pages.setdefault(page, hand_written(root, page))
            if not re.search(rf"(?<![\d,.])(?:{v}|{charts.num(v)})(?![\d]|,\d)", text):
                out.append(f"{name} is {v} in {DATA}, copied from {f['from']}, but the hand-written text of {page} "
                           "does not have that number")
        elif f["kind"] == "sum":
            got = sum(vals[o] for o in f["of"])
            if got != v:
                out.append(f"{name} is {v} in {DATA}, but the sum of {', '.join(f['of'])} is {got}")
        elif f["kind"] == "difference":
            got = vals[f["of"][0]] - sum(vals[o] for o in f["of"][1:])
            if got != v:
                out.append(f"{name} is {v} in {DATA}, but {f['of'][0]} minus {', '.join(f['of'][1:])} is {got}")
        if f.get("check_sum_of"):
            got = sum(vals[o] for o in f["check_sum_of"])
            if got != v:
                out.append(f"{name} is {v} in {DATA}, but the sum of {', '.join(f['check_sum_of'])} is {got}")
    for row in data["lists"]:
        parts = sum(vals[p] for p in row["parts"].values())
        if parts != vals[row["rows"]]:
            out.append(f"lists {row['volume']}, {row['list']}: its parts add up to {parts}, not to "
                       f"{row['rows']} = {vals[row['rows']]}")
    return out


# --------------------------------------------------------------------------
# blocks: each takes the data, the figures and the depth of its file, and returns its lines
# --------------------------------------------------------------------------


def fill(text: str, vals: dict[str, int]) -> str:
    return PLACEHOLDER.sub(lambda m: charts.num(vals[m[1]]), text)


def cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")


def table(headers: list[str], rows: list[list[str]]) -> list[str]:
    out = ["| " + " | ".join(cell(h.replace(r"\|", "|")) for h in headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for row in rows:
        if len(row) != len(headers):
            raise DataError(f"a table row has {len(row)} cells, want {len(headers)}: {row!r}")
        out.append("| " + " | ".join(cell(v) for v in row) + " |")
    return out


STAMP = ["", "<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>"]


def block_readme_summary(data: dict, vals: dict[str, int], depth: int) -> list[str]:
    return [f"- {fill(t, vals)}" for t in data["readme_summary"]]


def block_readme_status(data: dict, vals: dict[str, int], depth: int) -> list[str]:
    t = data["readme_status"]
    return table([fill(h, vals) for h in t["headers"]],
                 [[fill(c, vals) for c in row] for row in t["rows"]]) + STAMP


def block_readme_precision(data: dict, vals: dict[str, int], depth: int) -> list[str]:
    return [fill(data["readme_precision"], vals)] + STAMP


def block_status_table(data: dict, vals: dict[str, int], depth: int) -> list[str]:
    t = data["status_table"]
    rows = [[fill(r["label"], vals)] + [f"{STATES[c['state']]} {fill(c['text'], vals)}" for c in r["cells"]]
            for r in t["rows"]]
    return table([fill(h, vals) for h in t["headers"]], rows) + ["", STATE_LEGEND] + STAMP


def resolved_lists(data: dict, vals: dict[str, int]) -> list[dict]:
    return [{"volume": fill(r["volume"], vals), "list": fill(r["list"], vals), "rows": vals[r["rows"]],
             "parts": {k: vals[v] for k, v in r["parts"].items()}} for r in data["lists"]]


def resolved_precision(data: dict, vals: dict[str, int]) -> list[dict]:
    return [{"volume": fill(r["volume"], vals), **{k: vals[r[k]] for k in ("rows", "scored", "precision", "low", "high")}}
            for r in data["precision"]]


def block_lists_table(data: dict, vals: dict[str, int], depth: int) -> list[str]:
    lists = resolved_lists(data, vals)
    parts = charts.used_parts(lists)
    rows = [[r["volume"], r["list"], charts.num(r["rows"])]
            + [charts.num(r["parts"][k]) if k in r["parts"] else "—" for k, _, _, _ in parts] for r in lists]
    return table(["Volume", "List", "Rows"] + [p[3] for p in parts], rows) + STAMP


def block_precision_table(data: dict, vals: dict[str, int], depth: int) -> list[str]:
    rows = []
    for r in data["precision"]:
        every = {key: vals[ref] for key, ref in r["counting_all"].items()}
        rows.append([fill(r["volume"], vals), fill(r["population"], vals), charts.num(vals[r["scored"]]),
                     f"**{vals[r['precision']]}%**", f"{vals[r['low']]}–{vals[r['high']]}%",
                     fill(r["expected"], vals),
                     f"{every['precision']}% ({every['low']}–{every['high']}%) from {charts.num(every['scored'])}"])
    return table(["Volume", "Population the sample covers", "Items scored", "Precision", "95% interval",
                  "Expected real differences", "Counting the items shown at another place too"], rows) + STAMP


CHARTS = {
    "lists": (lambda data, vals: charts.lists_alt(resolved_lists(data, vals)),
              lambda data, vals, theme: charts.draw_lists(resolved_lists(data, vals), theme)),
    "precision": (lambda data, vals: charts.precision_alt(resolved_precision(data, vals)),
                  lambda data, vals, theme: charts.draw_precision(resolved_precision(data, vals), theme)),
}


def chart_block(name: str):
    def block(data: dict, vals: dict[str, int], depth: int) -> list[str]:
        alt = CHARTS[name][0](data, vals)
        prefix = "charts/" if depth == 1 else "../" * depth + "docs/charts/"
        return ["<picture>",
                f'  <source media="(prefers-color-scheme: dark)" srcset="{prefix}{name}-dark.svg">',
                f'  <img alt="{escape(alt, quote=True)}" src="{prefix}{name}-light.svg" width="880">',
                "</picture>"]
    return block


BLOCKS = {
    "readme-summary": block_readme_summary,
    "readme-status": block_readme_status,
    "readme-precision": block_readme_precision,
    "status-table": block_status_table,
    "chart-lists": chart_block("lists"),
    "lists-table": block_lists_table,
    "chart-precision": chart_block("precision"),
    "precision-table": block_precision_table,
}

# Every file with generated regions, and exactly the blocks it must carry, in order. A marker removed,
# renamed, moved to another page or repeated stops the run, so a page cannot silently stop being checked.
TARGETS = {
    "README.md": ("readme-summary", "readme-status", "readme-precision"),
    "docs/STATUS.md": ("status-table", "chart-lists", "lists-table"),
    "docs/HUMAN_REVIEW.md": ("chart-precision", "precision-table"),
}


# --------------------------------------------------------------------------
# markers and files
# --------------------------------------------------------------------------


def marker_name(line: str, suffix: str) -> str | None:
    text = line.strip()
    if not text.startswith(START_PREFIX) or not text.endswith(suffix):
        return None
    name = text[len(START_PREFIX):-len(suffix)]
    if not name or any(ch.isspace() for ch in name):
        raise DataError(f"malformed generated marker: {text!r}")
    return name


def render_file(root: Path, rel: str, data: dict, vals: dict[str, int]) -> str:
    path = root / rel
    if not path.exists():
        raise DataError(f"missing target file: {rel}")
    lines = path.read_text(encoding="utf-8").split("\n")
    depth = len(Path(rel).parts) - 1
    out: list[str] = []
    seen: list[str] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        name = marker_name(line, START_SUFFIX)
        if name is None:
            stray = marker_name(line, END_SUFFIX)
            if stray is not None:
                raise DataError(f"{rel}: end marker for {stray!r} with no start marker")
            out.append(line)
            index += 1
            continue
        if name not in BLOCKS:
            raise DataError(f"{rel}: unknown generated block {name!r}; known: {', '.join(sorted(BLOCKS))}")
        if name in seen:
            raise DataError(f"{rel}: generated block {name!r} appears twice")
        seen.append(name)
        out.append(line)
        index += 1
        while index < len(lines) and marker_name(lines[index], END_SUFFIX) != name:
            if lines[index].strip().startswith(START_PREFIX):
                raise DataError(f"{rel}: a marker inside the generated block {name!r}: {lines[index].strip()!r}")
            index += 1
        if index == len(lines):
            raise DataError(f"{rel}: generated block {name!r} is never closed")
        out.extend(BLOCKS[name](data, vals, depth))
        out.append(lines[index])
        index += 1
    if tuple(seen) != TARGETS[rel]:
        raise DataError(f"{rel}: generated blocks {seen} differ from the expected {list(TARGETS[rel])}")
    return "\n".join(out)


def render_charts(data: dict, vals: dict[str, int]) -> dict[str, str]:
    out = {}
    for name, (_, draw) in CHARTS.items():
        for theme_name, theme in charts.THEMES.items():
            out[f"{CHARTS_DIR}/{name}-{theme_name}.svg"] = draw(data, vals, theme)
    return out


def run(root: Path, check: bool) -> int:
    try:
        data = load(root)
        vals = validate(data)
        differences = check_figures(root, data, vals)
        rendered = {rel: render_file(root, rel, data, vals) for rel in TARGETS}
        drawn = render_charts(data, vals)
    except (DataError, charts.ChartError, KeyError, TypeError) as exc:
        print(f"render.py: error: {exc}", file=sys.stderr)
        return 2
    unused = sorted(set(BLOCKS) - {b for blocks in TARGETS.values() for b in blocks})
    if unused:
        print("render.py: error: blocks defined but in no file: " + ", ".join(unused), file=sys.stderr)
        return 2
    charts_dir = root / CHARTS_DIR
    strays = sorted(f"{CHARTS_DIR}/{p.name}" for p in charts_dir.glob("*.svg")
                    if f"{CHARTS_DIR}/{p.name}" not in drawn) if charts_dir.is_dir() else []
    if strays:
        print("render.py: error: chart files drawn from nothing in the data; remove them: " + ", ".join(strays),
              file=sys.stderr)
        return 2
    for d in differences:
        print(f"render.py: figure: {d}")
    if differences and not check:
        print(f"render.py: {len(differences)} figure(s) disagree with what they are counted, summed or copied from; "
              "nothing written", file=sys.stderr)
        return 1
    if check:
        drifted = []
        for rel, content in drawn.items():
            path = root / rel
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                drifted.append(rel)
                print(f"--- {rel}: missing or not as drawn from the data")
        for rel, content in rendered.items():
            current = (root / rel).read_text(encoding="utf-8")
            if current != content:
                drifted.append(rel)
                for line in difflib.unified_diff(current.split("\n"), content.split("\n"),
                                                 fromfile=f"{rel} (on disk)", tofile=f"{rel} (from data)",
                                                 lineterm="", n=0):
                    print(line)
        if differences or drifted:
            print(f"render.py: --check: {len(differences)} figure(s) disagree; {len(drifted)} file(s) differ from "
                  f"the data{': ' + ', '.join(drifted) if drifted else ''}; fix {DATA}, run python3 "
                  "tools/render.py and commit the result", file=sys.stderr)
            return 1
        copied = [f["from"].split(", ")[0].endswith(".md") for f in data["figures"].values() if f["kind"] == "copied"]
        print(f"render.py: --check: {len(data['figures'])} figures: {len(data['figures']) - len(copied)} counted or summed "
              f"again and agree, {sum(copied)} copied and found on the page they name, {copied.count(False)} copied from "
              f"the private scoring and not checked; {len(TARGETS)} page(s) and {len(drawn)} chart file(s) match the data")
        return 0
    charts_dir.mkdir(parents=True, exist_ok=True)
    changed = []
    for rel, content in {**drawn, **rendered}.items():
        path = root / rel
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            changed.append(rel)
    print(f"render.py: rewrote {len(changed)} file(s): {', '.join(changed)}" if changed else
          f"render.py: {len(TARGETS)} page(s) and {len(drawn)} chart file(s) already match the data")
    return 0


# --------------------------------------------------------------------------
# self-test
# --------------------------------------------------------------------------

COPIED = ("README.md", "METHODOLOGY.md", "docs/STATUS.md", "docs/HUMAN_REVIEW.md", DATA, "errata/vol1.md", "errata/vol2.md",
          "errata/vol1-source-changes.diff", ADDED)


def edit(root: Path, rel: str, old: str, new: str) -> None:
    path = root / rel
    text = path.read_text(encoding="utf-8")
    if text.count(old) < 1:
        raise AssertionError(f"self-test setup: {old!r} is not in {rel}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def edit_data(root: Path, change) -> None:
    path = root / DATA
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def region(root: Path, rel: str, name: str) -> str:
    text = (root / rel).read_text(encoding="utf-8")
    return text.split(f"{START_PREFIX}{name}{START_SUFFIX}")[1].split(f"{START_PREFIX}{name}{END_SUFFIX}")[0]


def figure_value(root: Path, name: str) -> int:
    return json.loads((root / DATA).read_text(encoding="utf-8"))["figures"][name]["value"]


def case_hand_edit(rel: str, name: str | None, pattern: str, figure: str):
    """A hand edit of one figure as a page or chart shows it, inside the region `name` if one is given (and
    asserted to land there). `pattern` holds {} where the figure's current value stands; the edit writes the
    value plus one. The value is read from the data file, so a routine update of the figure needs no change
    here."""
    def mutate(root: Path) -> None:
        value = figure_value(root, figure)
        old, new = pattern.replace("{}", charts.num(value)), pattern.replace("{}", charts.num(value + 1))
        before = region(root, rel, name) if name else (root / rel).read_text(encoding="utf-8")
        if old not in before:
            raise AssertionError(f"self-test setup: {old!r} is not in {f'the region {name} of ' if name else ''}{rel}")
        edit(root, rel, before, before.replace(old, new, 1))
    return mutate


def placeholders_left(root: Path) -> list[str]:
    """Figure names left as {name} in a generated region or a chart file."""
    texts = [(f"{rel}, {name}", region(root, rel, name)) for rel, names in TARGETS.items() for name in names]
    texts += [(f"{CHARTS_DIR}/{p.name}", p.read_text(encoding="utf-8"))
              for p in sorted((root / CHARTS_DIR).glob("*.svg"))]
    return [f"{where}: {{{m}}}" for where, text in texts for m in PLACEHOLDER.findall(text)]


def generated(root: Path) -> dict[str, str]:
    """Every page with generated regions and every chart file, as they are on disk."""
    paths = [root / rel for rel in TARGETS] + sorted((root / CHARTS_DIR).glob("*.svg"))
    return {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in paths}


def rendered_from_data(root: Path) -> dict[str, str]:
    """Every page and chart file as the data gives it, whether or not the figures agree."""
    data = load(root)
    vals = validate(data)
    return {**{rel: render_file(root, rel, data, vals) for rel in TARGETS}, **render_charts(data, vals)}


def selftest() -> int:
    def write_mode_refuses(root: Path) -> int:
        """render.py, asked to write, must leave every page and chart as it was. The planted fault must be one
        that would change a generated file, or a write could not be seen."""
        before = generated(root)
        if all(before.get(rel) == content for rel, content in rendered_from_data(root).items()):
            raise AssertionError("self-test setup: the planted fault changes no generated file")
        code = run(root, check=False)
        if generated(root) != before:
            return 99
        return code

    def sum_with_pages_current(root: Path) -> None:
        """A sum one too high, with every page and chart then written from the data, so that nothing but the
        sum check can find it: vol2_set_aside is in no other sum and no check_sum_of."""
        bump("vol2_set_aside")(root)
        for rel, content in rendered_from_data(root).items():
            (root / rel).write_text(content, encoding="utf-8")

    def drop_last_span(root: Path) -> None:
        last = figure_value(root, "vol2_spans")
        text = (root / "errata/vol2.md").read_text(encoding="utf-8")
        rows = [s for s in text.split("\n") if s.startswith(f"| {last} |")]
        if len(rows) != 1:
            raise AssertionError(f"self-test setup: errata/vol2.md has no single row {last}")
        edit(root, "errata/vol2.md", rows[0] + "\n", "")

    def misplaced_as_confirmed(root: Path) -> None:
        text = (root / "errata/vol1.md").read_text(encoding="utf-8")
        row = next((s for s in text.split("\n") if "| misplaced picture —" in s), None)
        if row is None:
            raise AssertionError("self-test setup: errata/vol1.md has no misplaced entry")
        edit(root, "errata/vol1.md", row + "\n", row.split("| misplaced picture —")[0] + "| confirmed by the human check |\n")

    def drop_shown_row(root: Path) -> None:
        text = (root / SHOWN[0]).read_text(encoding="utf-8")
        row = next((s for s in text.split("\n") if s.startswith("| sample, ") and "| left out of the score" in s), None)
        if row is None:
            raise AssertionError(f"self-test setup: {SHOWN[0]} has no such row")
        edit(root, SHOWN[0], row + "\n", "")

    def add_entry(ahead: int):
        """A new entry at the end of the last text block of the additions page, numbered `ahead` after the last
        one, with the data file as it was."""
        def mutate(root: Path) -> None:
            last = vol1_report(root) + figure_value(root, "vol1_added")
            text = (root / ADDED).read_text(encoding="utf-8")
            at = text.index("\n```\n", text.index(f"\n{last}. "))
            block = f"\n\n{last + ahead}. *1·1, p. 98, no image\nold line\nold ==> new\n(a planted entry)"
            (root / ADDED).write_text(text[:at] + block + text[at:], encoding="utf-8")
        return mutate

    def marker_refused(root: Path) -> int:
        """render.py, asked to write, must stop at a marker inside a region and leave every file as it was."""
        before = generated(root)
        code = run(root, check=False)
        return 99 if generated(root) != before else code

    def into_status_table(*lines: str):
        """The lines put into the README's status-table region, after its first row."""
        def mutate(root: Path) -> None:
            before = region(root, "README.md", "readme-status")
            head, rest = before.split("\n|---", 1)
            edit(root, "README.md", before, "\n".join([head, *lines]) + "\n|---" + rest)
        return mutate

    def one_end_bare(end: str, other: str):
        """One end of the precision line's interval written as its number, the other left as {name}."""
        def change(d: dict) -> None:
            value = d["figures"][end]["value"]
            text = d["readme_precision"]
            if f"{{{end}}}" not in text or f"{{{other}}}" not in text:
                raise AssertionError("self-test setup: the precision line has no such interval")
            d["readme_precision"] = text.replace(f"{{{end}}}", str(value))
        return lambda root: edit_data(root, change)

    def circular(root: Path) -> None:
        """A copied figure moved out of the hand-written text, so that only the generated table still has it."""
        text = (root / "docs/STATUS.md").read_text(encoding="utf-8")
        head, tail = text.split("## Details by volume", 1)
        value = charts.num(figure_value(root, "vol2_pages"))
        if value not in tail or value not in head:
            raise AssertionError("self-test setup: vol2_pages is not in both parts of docs/STATUS.md")
        (root / "docs/STATUS.md").write_text(head + "## Details by volume" + tail.replace(value, "all"),
                                             encoding="utf-8")

    def bump(name: str):
        """The figure's current value plus one."""
        return lambda root: edit_data(root, lambda d: d["figures"][name].update(value=d["figures"][name]["value"] + 1))

    def strip_markers(root: Path) -> None:
        for suffix in (START_SUFFIX, END_SUFFIX):
            edit(root, "docs/STATUS.md", f"{START_PREFIX}chart-lists{suffix}\n", "")

    def label_shown_unfilled(root: Path) -> None:
        """A figure name in a status row's label, with the page showing it as the name, not its value."""
        data = json.loads((root / DATA).read_text(encoding="utf-8"))
        label = data["status_table"]["rows"][0]["label"]
        unfilled = f"{label} ({{{next(iter(data['figures']))}}})"
        edit_data(root, lambda d: d["status_table"]["rows"][0].update(label=unfilled))
        before = region(root, "docs/STATUS.md", "status-table")
        shown = cell(fill(label, validate(data)))
        if f"| {shown} |" not in before:
            raise AssertionError(f"self-test setup: {shown!r} is not a label in docs/STATUS.md's status table")
        edit(root, "docs/STATUS.md", before, before.replace(f"| {shown} |", f"| {cell(unfilled)} |", 1))

    def templated_label_shown_unfilled(root: Path) -> None:
        """The first status row's label already carries a figure name and the pages are rendered from it; then
        the page shows a further figure name in place of its value."""
        first = next(iter(json.loads((root / DATA).read_text(encoding="utf-8"))["figures"]))
        edit_data(root, lambda d: d["status_table"]["rows"][0].update(
            label=d["status_table"]["rows"][0]["label"] + f" ({{{first}}})"))
        if run(root, check=False) or run(root, check=True):
            raise AssertionError("self-test setup: a label carrying a figure name did not render and check cleanly")
        label_shown_unfilled(root)

    def names_in_headers(root: Path) -> None:
        """Figure names in a header of the README's status table and of docs/STATUS.md's."""
        first = next(iter(json.loads((root / DATA).read_text(encoding="utf-8"))["figures"]))

        def change(d: dict) -> None:
            d["readme_status"]["headers"][0] += f" ({{{first}}})"
            d["status_table"]["headers"][-1] += f" ({{{first}}})"
        edit_data(root, change)

    def name_in_precision_volume(root: Path) -> None:
        """A figure name in a volume label of the precision results, which the table, the chart and its alt
        text show."""
        first = next(iter(json.loads((root / DATA).read_text(encoding="utf-8"))["figures"]))
        edit_data(root, lambda d: d["precision"][0].update(volume=d["precision"][0]["volume"] + f" ({{{first}}})"))

    def names_in_labels(root: Path) -> None:
        """Figure names in a status row's label and in a list's volume and name."""
        data = json.loads((root / DATA).read_text(encoding="utf-8"))
        first = next(iter(data["figures"]))
        smallest = min(data["figures"], key=lambda n: data["figures"][n]["value"])

        def change(d: dict) -> None:
            d["status_table"]["rows"][0]["label"] += f" ({{{first}}})"
            d["lists"][0]["list"] += f" ({{{first}}})"
            d["lists"][-1]["volume"] = f"Vol {{{smallest}}}"
        edit_data(root, change)

    def header_one_cell(root: Path) -> int:
        """render.py writes; then the header row of docs/STATUS.md's status table must have one cell per column,
        with the planted pipe escaped, and --check must pass."""
        code = run(root, check=False)
        if code:
            return code
        lines = region(root, "docs/STATUS.md", "status-table").split("\n")
        rules = [i for i, line in enumerate(lines) if re.fullmatch(r"\|(---\|)+", line)]
        if len(rules) != 1 or rules[0] == 0:
            print("docs/STATUS.md's status table has no single delimiter row under a header")
            return 1
        header, columns = lines[rules[0] - 1], lines[rules[0]].count("---")
        cells = re.split(r"(?<!\\)\|", header.strip())[1:-1]
        if len(cells) != columns or "\\| a pipe" not in header:
            print(f"the header row has {len(cells)} cells over {columns} columns: {header}")
            return 1
        return run(root, check=True)

    def renders_filled(root: Path) -> int:
        """render.py writes; then no figure name may be left as {name}, and --check must pass."""
        code = run(root, check=False)
        if code:
            return code
        left = placeholders_left(root)
        if left:
            print("figure names left unfilled: " + "; ".join(left))
            return 1
        return run(root, check=True)

    cases = [
        ("the repository as it is", None, True, 0),
        ("a count edited by hand in the README's generated table",
         case_hand_edit("README.md", "readme-status", "{}", "vol2_candidates"), True, 1),
        ("a count edited by hand in docs/STATUS.md's generated table",
         case_hand_edit("docs/STATUS.md", "status-table", "{}", "vol3_candidates"), True, 1),
        ("a count edited by hand in the table beside the lists chart",
         case_hand_edit("docs/STATUS.md", "lists-table", "| {} |", "vol1_body_rows"), True, 1),
        ("a precision edited by hand in docs/HUMAN_REVIEW.md's generated table",
         case_hand_edit("docs/HUMAN_REVIEW.md", "precision-table", "**{}%**", "vol2_precision"), True, 1),
        ("a count edited by hand in the README's precision line",
         case_hand_edit("README.md", "readme-precision", "{}", "all_scored"), True, 1),
        ("a count edited in a chart file",
         case_hand_edit(f"{CHARTS_DIR}/lists-dark.svg", None, ">{}<", "vol2_candidates"), True, 1),
        ("a chart file missing", lambda root: (root / f"{CHARTS_DIR}/precision-light.svg").unlink(), True, 1),
        ("hand-written text added outside the markers",
         lambda root: edit(root, "docs/STATUS.md", "## Details by volume", "A new sentence.\n\n## Details by volume"),
         True, 0),
        ("a counted figure that errata/vol2.md does not give", bump("vol2_spans"), True, 1),
        ("a counted figure the pages show that errata/vol2.md does not give, re-rendered: render.py refuses to "
         "write", bump("vol2_unapplied_errata"), write_mode_refuses, 1),
        ("the last row removed from errata/vol2.md section 3", drop_last_span, True, 1),
        ("a misplaced entry of errata/vol1.md written as confirmed", misplaced_as_confirmed, True, 1),
        ("a row taken out of the table of items shown at another place", drop_shown_row, True, 1),
        ("an entry added to errata/vol1-additions/README.md without the data file", add_entry(1), True, 1),
        ("an entry added there with a number left out before it", add_entry(2), True, 2),
        ("a sum that does not add up, with the pages and charts written from it", sum_with_pages_current, True, 1),
        ("a figure name in a status row's label, shown on the page as the name", label_shown_unfilled, True, 1),
        ("the same, where the label already carries a figure name", templated_label_shown_unfilled, True, 1),
        ("figure names in a status row's label and a list's volume and name, re-rendered: filled in",
         names_in_labels, renders_filled, 0),
        ("figure names in the headers of both status tables, re-rendered: filled in", names_in_headers,
         renders_filled, 0),
        ("a pipe in a header of docs/STATUS.md's status table, re-rendered: one cell, the pipe escaped",
         lambda root: edit_data(root, lambda d: d["status_table"]["headers"].__setitem__(
             -1, d["status_table"]["headers"][-1] + " | a pipe")), header_one_cell, 0),
        ("a figure name in a volume label of the precision results, re-rendered: filled in in the table, the "
         "chart and its alt text", name_in_precision_volume, renders_filled, 0),
        ("a number written straight into a cell's text",
         lambda root: edit_data(root, lambda d: d["status_table"]["rows"][0]["cells"][1].update(
             text="215 body rows pass both judges")), True, 2),
        ("a number written straight into a table header",
         lambda root: edit_data(root, lambda d: d["status_table"]["headers"].__setitem__(1, "Blind scan reading 2")),
         True, 2),
        ("a number written straight into a volume label of the precision results",
         lambda root: edit_data(root, lambda d: d["precision"][0].update(volume="Vol 1")), True, 2),
        ("the upper end of an interval written as a number, the lower end left as a figure",
         one_end_bare("all_precision_high", "all_precision_low"), True, 2),
        ("the lower end written as a number, the upper end left as a figure",
         one_end_bare("all_precision_low", "all_precision_high"), True, 2),
        ("a number that looks like a year at the end of an interval",
         lambda root: edit_data(root, lambda d: d["readme_status"]["rows"][0].__setitem__(2, "{vol1_added}–1900")),
         True, 2),
        ("a second start marker inside its own region", into_status_table(
            f"{START_PREFIX}readme-status{START_SUFFIX}"), marker_refused, 2),
        ("a whole region of another page inside a region", into_status_table(
            f"{START_PREFIX}lists-table{START_SUFFIX}", f"{START_PREFIX}lists-table{END_SUFFIX}"), marker_refused, 2),
        ("a copied figure that the hand-written text of its page does not have", bump("vol2_pages"),
         write_mode_refuses, 1),
        ("a copied figure that only a generated table still has", circular, True, 1),
        ("an unknown figure in a cell's text",
         lambda root: edit_data(root, lambda d: d["readme_status"]["rows"][2].__setitem__(2, "{vol9_rows} rows")),
         True, 2),
        ("a copied figure nothing shows or checks",
         lambda root: edit_data(root, lambda d: d["figures"].update(
             spare={"value": 1, "kind": "copied", "from": "nowhere", "what": "nothing"})), True, 2),
        ("a generated region's markers removed", strip_markers, True, 2),
        ("a chart file nothing draws",
         lambda root: (root / f"{CHARTS_DIR}/old-light.svg").write_text("<svg/>", encoding="utf-8"), True, 2),
    ]
    failures = []
    for name, mutate, mode, want in cases:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in COPIED:
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(REPO / rel, root / rel)
            shutil.copytree(REPO / CHARTS_DIR, root / CHARTS_DIR)
            sink = io.StringIO()
            with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
                try:
                    if mutate:
                        mutate(root)
                    got = run(root, check=True) if mode is True else mode(root)
                except AssertionError as exc:
                    got = f"setup failed: {exc}"
            if got != want:
                failures.append(f"{name}: got {got}, want {want}\n    " + sink.getvalue().strip().replace("\n", "\n    "))
    if failures:
        print("render.py self-test FAILED:")
        for f in failures:
            print(f"  {f}")
        return 1
    print(f"render.py self-test: ok ({len(cases)} cases: the unchanged repository passes; hand edits inside "
          "generated tables, the precision line and a chart, a missing chart, a counted figure that disagrees with "
          "the errata lists, a row removed from them, an entry added without the data file, a misplaced entry written as confirmed, a sum that does not add up on pages written from it, "
          "a copied figure that is not in the hand-written text of its page and a "
          "label showing a figure's name in place of its value fail the check, and render.py refuses to write "
          "over such a figure; figure names in a row label, a list's volume and name, the status tables' headers "
          "and a precision volume label are filled in; a pipe in a header renders as one cell; a number written "
          "into a cell's text, a header, a "
          "volume label or one end of an interval, an unknown or unused figure, removed markers, a marker inside a "
          "region and a stray chart file are errors; "
          "hand-written text outside the markers passes)")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Render the generated tables and charts from data/audit.json.")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 if anything differs")
    parser.add_argument("--selftest", action="store_true", help="check the checker on planted faults")
    parser.add_argument("--root", type=Path, default=REPO, help="the repository (default: this script's)")
    parser.add_argument("--version", action="version", version=f"render.py {VERSION} (charts.py {charts.VERSION})")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    return run(args.root, args.check)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
