"""The two charts of docs/charts/, drawn as SVG text from data/audit.json: where each list of rows stands
(lists) and the precision the human sample measured (precision).

Each chart is drawn twice, once for GitHub's light theme and once for its dark theme (NAME-light.svg,
NAME-dark.svg); the pages show the pair through a <picture> element whose dark source is chosen by
prefers-color-scheme. tools/render.py writes and checks these files.

The values of the palette and of the type are those of the companion Lean repository's chart module
(principia-mathematica-lean, scripts/charts.py), which took them from the macos-on-x86-amd64-vm tracker:
width 880, the font, the surfaces, the inks, the four state colours and the other categorical colours.

Each colour has one meaning in this repository:

    violet       sent upstream, after a person confirmed each row
    pink         sent upstream, though the reviewer had been shown another place than the row's
    green        confirmed by a person, not sent yet
    orange       checked by a person one by one, not confirmed (held or removed)
    blue         covered by the blind precision sample; and the precision estimate for those rows
    gray         read by AI models, awaiting human check
    pale         set aside by the pipeline, each with a reason

Every chart has a legend, prints each count in its part of the bar or, where it does not fit, after the bar
beside a square of the part's colour, keeps a fixed order, and every figure in it
is also in a table beside it on the page that shows it. The alternative text is generated from the same
data. Standard library only. Text widths are estimated generously, so labels have room to spare.
"""

from __future__ import annotations

import xml.dom.minidom
from html import escape

VERSION = "1.3.0"

WIDTH = 880
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "light": {
        "surface": "#ffffff", "ink": "#1f2328", "ink2": "#59636e",
        "grid": "#e7e7e7", "axis": "#c2c2c2",
        "done": "#008a17", "in progress": "#257de0", "not started": "#9c9c9c", "superseded": "#c4c4c4",
        "violet": "#6a4ce2", "orange": "#f47230", "pink": "#c2388f",
    },
    "dark": {
        "surface": "#0d1117", "ink": "#f0f6fc", "ink2": "#9198a1",
        "grid": "#262c36", "axis": "#474747",
        "done": "#0aac23", "in progress": "#338ced", "not started": "#8b949e", "superseded": "#484f58",
        "violet": "#9887ef", "orange": "#e76624", "pink": "#e277b5",
    },
}

# The parts a list's rows fall into, in bar order: (key in data/audit.json, colour, legend text, table header).
PARTS = (
    ("sent", "violet", "sent upstream, after a person confirmed each", "Sent upstream"),
    ("sent_misplaced", "pink", "sent upstream, but the reviewer was shown another place",
     "Sent, but shown at another place"),
    ("confirmed", "done", "confirmed by a person, not sent yet", "Confirmed by a person, not sent"),
    ("not_confirmed", "orange", "checked one by one, not confirmed (held or removed)",
     "Checked one by one, not confirmed"),
    ("sampled", "in progress", "covered by the precision sample",
     "Covered by the precision sample"),
    ("unchecked", "not started", "read by AI models, awaiting human check",
     "Read by AI, awaiting human check"),
    ("set_aside", "superseded", "set aside by the pipeline, with a reason", "Set aside"),
)
PART_KEYS = tuple(p[0] for p in PARTS)
LABEL_INKS = ("#ffffff", "#0b0b0b")
WIDE = set("✱—–·")


class ChartError(Exception):
    """A data shape the charts cannot draw."""


# --------------------------------------------------------------------------
# primitives
# --------------------------------------------------------------------------


def luminance(hex_colour: str) -> float:
    """WCAG relative luminance of a #rrggbb colour."""
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def ink_on(fill: str) -> str:
    """White or near-black, whichever reads better on a fill."""
    return max(LABEL_INKS, key=lambda ink: contrast(ink, fill))


def text_width(text: str, size: float, bold: bool = False) -> float:
    """A deliberately generous estimate of rendered text width."""
    em = 0.70 if bold else 0.64
    return sum(1.05 if c in WIDE else em for c in text) * size


def wrap(text: str, size: float, width: float, bold: bool = False) -> list[str]:
    """Word-wrap text to a width; a single long word keeps its own line."""
    lines: list[str] = []
    line = ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if line and text_width(candidate, size, bold) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def num(n: int) -> str:
    return f"{n:,}"


def label(x: float, y: float, text: str, fill: str, size: float = 12, anchor: str = "start",
          bold: bool = False) -> str:
    weight = ' font-weight="700"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}"{weight} '
            f'text-anchor="{anchor}">{escape(text)}</text>')


def rect(x: float, y: float, w: float, h: float, fill: str, radius: float = 0) -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{radius}" '
            f'fill="{fill}"/>')


def line(x1: float, y1: float, x2: float, y2: float, colour: str, width: float = 1) -> str:
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"/>')


def legend(x: float, y: float, entries: list[tuple[str, str]], theme: dict,
           right: float = WIDTH - 16) -> tuple[list[str], float]:
    """Swatch legend entries (colour key, text), wrapping onto new rows; returns the parts and the last row's y."""
    parts: list[str] = []
    x0 = x
    for key, text in entries:
        w = 16 + text_width(text, 12) + 18
        if x + w > right and x > x0:
            x, y = x0, y + 20
        parts.append(rect(x, y - 9, 10, 10, theme[key], radius=2))
        parts.append(label(x + 16, y, text, theme["ink2"]))
        x += w
    return parts, y


def heading(title: str, subtitle: str, theme: dict) -> tuple[list[str], float]:
    """The title and a wrapped subtitle; returns the parts and the y below them."""
    parts = [label(16, 26, title, theme["ink"], size=15, bold=True)]
    y = 46.0
    for text in wrap(subtitle, 12, WIDTH - 32):
        parts.append(label(16, y, text, theme["ink2"]))
        y += 16
    return parts, y


def document(title: str, description: str, height: float, body: list[str], theme: dict) -> str:
    height = round(height)
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" role="img" font-family="{FONT}">')
    svg = "\n".join([head, f"<title>{escape(title)}</title>", f"<desc>{escape(description)}</desc>",
                     rect(0, 0, WIDTH, height, theme["surface"]), *body, "</svg>", ""])
    errors = check_layout(svg)
    if errors:
        raise ChartError(f"{title}: " + "; ".join(errors))
    return svg


def check_layout(svg: str) -> list[str]:
    """Every text inside the image and no two texts overlapping, by this module's generous width estimate."""
    doc = xml.dom.minidom.parseString(svg.encode("utf-8"))
    root = doc.documentElement
    width, height = float(root.getAttribute("width")), float(root.getAttribute("height"))
    boxes, errors = [], []
    for t in doc.getElementsByTagName("text"):
        s = "".join(n.data for n in t.childNodes if n.nodeType == n.TEXT_NODE)
        x, y, size = float(t.getAttribute("x")), float(t.getAttribute("y")), float(t.getAttribute("font-size"))
        w = text_width(s, size, t.getAttribute("font-weight") == "700")
        anchor = t.getAttribute("text-anchor") or "start"
        x0 = x if anchor == "start" else (x - w / 2 if anchor == "middle" else x - w)
        box = (x0, y - 0.8 * size, x0 + w, y + 0.24 * size, s)
        if box[0] < 0 or box[1] < 0 or box[2] > width or box[3] > height:
            errors.append(f"text outside the image: {s!r}")
        boxes.append(box)
    boxes.sort()
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if b[0] >= a[2]:
                break
            if a[1] < b[3] and b[1] < a[3]:
                errors.append(f"overlap: {a[4]!r} / {b[4]!r}")
    return errors


# --------------------------------------------------------------------------
# the lists chart
# --------------------------------------------------------------------------

LIST_LABEL_X = 82
BAR_X = 330
BAR_RIGHT = WIDTH - 70
BAR_H = 18


def used_parts(lists: list[dict]) -> list[tuple]:
    present = {k for row in lists for k in row["parts"]}
    return [p for p in PARTS if p[0] in present]


def lists_alt(lists: list[dict]) -> str:
    """The alternative text: every list with its rows and parts, so the chart says nothing the text does not."""
    names = {p[0]: p[2] for p in PARTS}
    items = []
    for row in lists:
        parts = "; ".join(f"{num(n)} {names[k]}" for k, n in row["parts"].items())
        items.append(f"{row['volume']}, {row['list']}: {num(row['rows'])} ({parts})")
    return ("Bar chart: the audit status of rows in each list; lists of one volume overlap "
            "and are not added together. " + ". ".join(items) + ". The counts are also in the table below.")


def draw_lists(lists: list[dict], theme: dict) -> str:
    """One bar per list, its rows split into the parts of PARTS, all bars on one scale."""
    if not lists:
        raise ChartError("no lists to draw")
    for row in lists:
        unknown = set(row["parts"]) - set(PART_KEYS)
        if unknown:
            raise ChartError(f"unknown part(s) {sorted(unknown)} in the list {row['list']!r}")
        if sum(row["parts"].values()) != row["rows"]:
            raise ChartError(f"the parts of {row['list']!r} do not add up to its {row['rows']} rows")
    body, y = heading("Where each list stands",
                      "Rows in each list, by audit status. Lists of one volume overlap "
                      "and are not added together.", theme)
    entries = [(colour, text) for _, colour, text, _ in used_parts(lists)]
    parts, y = legend(16, y + 10, entries, theme)
    body += parts
    y += 24
    top = max(row["rows"] for row in lists)
    scale = (BAR_RIGHT - BAR_X) / top
    previous = None
    for row in lists:
        if row["volume"] != previous:
            if previous is not None:
                body.append(line(16, y - 4, WIDTH - 16, y - 4, theme["grid"]))
                y += 6
            body.append(label(16, y + 13, row["volume"], theme["ink"], bold=True))
            previous = row["volume"]
        texts = wrap(row["list"], 12, BAR_X - LIST_LABEL_X - 12)
        for i, text in enumerate(texts):
            body.append(label(LIST_LABEL_X, y + 13 + 15 * i, text, theme["ink"]))
        x = BAR_X
        body.append(f'<rect x="{BAR_X:.1f}" y="{y:.1f}" width="{BAR_RIGHT - BAR_X:.1f}" height="{BAR_H:.1f}" rx="3" '
                    f'fill="none" stroke="{theme["grid"]}"/>')
        beside = []
        for key, colour, _, _ in PARTS:
            n = row["parts"].get(key, 0)
            if not n:
                continue
            w = n * scale
            fill = theme[colour]
            body.append(rect(x, y, max(w - 2, 3), BAR_H, fill, radius=min(3, max(w - 2, 3) / 2)))
            text = num(n)
            if text_width(text, 11) + 6 <= w - 2:
                body.append(label(x + (w - 2) / 2, y + 13, text, ink_on(fill), size=11, anchor="middle"))
            else:
                beside.append((text, fill))
            x += w
        x += 8
        for text, fill in beside:
            if x + 13 + text_width(text, 11) > BAR_RIGHT:
                raise ChartError(f"no room after the bar of {row['list']!r} for the count {text}")
            body.append(rect(x, y + 5, 8, 8, fill, radius=2))
            body.append(label(x + 12, y + 13, text, theme["ink"], size=11))
            x += 24 + text_width(text, 11)
        body.append(label(BAR_RIGHT + 8, y + 13, num(row["rows"]), theme["ink"], bold=True))
        y += max(BAR_H, 15 * len(texts)) + 12
    return document("Where each list stands", lists_alt(lists), y + 8, body, theme)


# --------------------------------------------------------------------------
# the precision chart
# --------------------------------------------------------------------------

AXIS_LO, AXIS_HI = 50, 100
PX0, PX1 = 250, 640
PRECISION_TITLE = "Precision in the human sample (blind, but for one answer)"


def precision_alt(rows: list[dict]) -> str:
    items = [f"{r['volume']} {r['precision']}% ({r['low']}–{r['high']}%) from {num(r['scored'])} items scored, "
             f"covering {num(r['rows'])} rows" for r in rows]
    return ("Dot plot of estimated candidate precision. The share of scored candidates for which the reviewer "
            "selected the proposed print reading is reweighted to the population each estimate covers. Each dot has "
            "a 95% interval. Items shown at another place are left out. One scored answer followed an unblinded "
            "discussion. "
            + "; ".join(items) + ". The figures are also in the table below.")


def draw_precision(rows: list[dict], theme: dict) -> str:
    """One row per volume and one for all three: the estimate as a dot, its 95% interval as a line."""
    if not rows:
        raise ChartError("no precision rows to draw")
    for r in rows:
        if not (AXIS_LO <= r["low"] <= r["precision"] <= r["high"] <= AXIS_HI):
            raise ChartError(f"{r['volume']}: {r['low']} <= {r['precision']} <= {r['high']} does not hold "
                             f"within {AXIS_LO}-{AXIS_HI}%")
    body, y = heading(PRECISION_TITLE,
                      "The share of scored items where the reviewer picked the print reading the pipeline "
                      "proposed, reweighted to the rows each estimate covers, with its 95% interval (Wilson's, "
                      "at the effective sample size). Items shown at another place are left out.", theme)
    colour = theme["in progress"]
    entries = [("in progress", "estimate (dot) and 95% interval (line), for the rows the sample covers")]
    parts, y = legend(16, y + 10, entries, theme)
    body += parts
    y += 28

    def px(p: float) -> float:
        return PX0 + (p - AXIS_LO) / (AXIS_HI - AXIS_LO) * (PX1 - PX0)

    row_h = 40
    top = y
    bottom = y + row_h * len(rows)
    for tick in range(AXIS_LO, AXIS_HI + 1, 10):
        body.append(line(px(tick), top - 6, px(tick), bottom, theme["grid"]))
        body.append(label(px(tick), bottom + 16, f"{tick}%", theme["ink2"], size=11, anchor="middle"))
    for r in rows:
        mid = y + row_h / 2
        bold = r["volume"].lower().startswith("all")
        body.append(label(16, mid - 2, r["volume"], theme["ink"], bold=bold))
        body.append(label(16, mid + 13, f"{num(r['scored'])} items scored, {num(r['rows'])} rows",
                          theme["ink2"], size=11))
        body.append(line(px(r["low"]), mid, px(r["high"]), mid, colour, width=2.5))
        for end in (r["low"], r["high"]):
            body.append(line(px(end), mid - 6, px(end), mid + 6, colour, width=2))
        body.append(f'<circle cx="{px(r["precision"]):.1f}" cy="{mid:.1f}" r="{6 if bold else 5}" '
                    f'fill="{colour}" stroke="{theme["surface"]}" stroke-width="1.5"/>')
        body.append(label(PX1 + 24, mid + 4, f"{r['precision']}% ({r['low']}–{r['high']}%)", theme["ink"],
                          bold=bold))
        y += row_h
    body.append(line(PX0, bottom, PX1, bottom, theme["axis"]))
    return document(PRECISION_TITLE, precision_alt(rows), bottom + 30, body, theme)
