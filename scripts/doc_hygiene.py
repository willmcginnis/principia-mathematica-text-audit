#!/usr/bin/env python3
"""Documentation check for the Markdown pages of this repository. Three checks:

 A. Edit notes: a line that records when or by whom a page was edited ("added on 2026-10-04", "moved here from
    the README on 2026-10-12", "(revised 2026-10-11, ...)", "2026-12-02: updated this page", "(maintainer)",
    "last revised"). The commit history is the record of who changed what and when (CONTRIBUTING.md, "Code and
    documents").
 B. Restated principles: a principle that has one home (PRINCIPLES below) stated again in another page without a
    link to that home. A paragraph counts as a restatement if its visible text (a link shown as its label) contains
    one of the principle's phrases, or if it shares enough runs of 6 words with the principle's paragraph in its
    home: 8 runs, or every run that paragraph has if it has fewer than 8. The link must be an inline link
    [label](path) to the home page, and to the home's section where PRINCIPLES names one; an image, a link inside
    inline code and an unclosed link do not count.
 C. Dates: a date ("2026-10-11", "2026-10-08/10", "_2026-10-11_", "11 October 2026", "Oct. 11, 2026",
    "28 November", "Dec. 2", "Nov 28", "October 2026", "2026-11", "28/11/2026", "12/2/26") anywhere but in a table
    cell that may carry one. A date in a heading or in running text, list items included, is always a finding, and
    running text is read across line breaks, so a date wrapped between two lines is seen. A table (with or without
    outer pipes) is a header row followed by a divider row. A table cell may carry a date only (1) in the
    correspondence table: the first table in the first section headed CORRESPONDENCE[1] on CORRESPONDENCE[0]; (2)
    in a column headed "Measured"; or (3) as a source file's Last-Modified date (YYYY-MM-DD, in code style or not)
    in a cell that also gives the file's size in bytes and its sha256 or SHA-256 digest (64 hex digits); any other
    date in that cell is a finding. Link destinations and bare URLs are not read, so a dated address is not a date.
    A year alone ("the 1910 first edition"), a page range ("pp. 1910-12", also when "pp." ends the line before) and
    a count that cannot be a day and month ("12/32/70") are not dates. The marker <!-- dated-fact -->, which once
    exempted a line, exempts nothing and is reported where it is left.

Exempt: the CHANGELOG.md at the root (from checks A and C, not from B) and fenced code blocks. Every directory is checked except
those in SKIP_DIRS, so Markdown under .github/ is checked too.

Usage: python3 scripts/doc_hygiene.py [--root DIR]   exit 0 clean, 1 findings, 2 setup error
       python3 scripts/doc_hygiene.py --selftest     plants each kind of finding in a scratch tree and checks the
                                                     result; exit 0 if the checker behaves, 1 if not
Standard library only.
"""
import io
import os
import re
import sys
import tempfile

RETIRED_MARKER = "<!-- dated-fact -->"
SKIP_DIRS = {".git", "work", "__pycache__", "node_modules", ".venv", "venv", ".tox", ".pytest_cache",
             ".mypy_cache", ".ruff_cache"}
EXEMPT_FILES = {"CHANGELOG.md"}  # paths from the root, exempt from checks A and C

# Check A: words that say a page was edited. A date within WINDOW words after one of them, in the same sentence,
# is an edit note ("Fixed on 2026-10-04:"); so is one of them right after a date ("(2026-10-12, moved)",
# "2026-12-02: updated"). A blank line and a heading end a sentence.
EDIT_WORDS = {"added", "updated", "revised", "edited", "moved", "amended", "rewritten", "reworded", "renamed",
              "fixed", "changed", "introduced", "inserted", "reworked", "rewrote", "copied", "removed"}
WINDOW = 8
WHO = {"maintainer", "will", "author", "claude"}  # "added by the maintainer", with or without a date
PHRASES = ["(maintainer)", "at will's request", "last revised", "last updated", "last edited", "last modified",
           "last changed"]

# Check B: each principle's home, the section of it a link must name (if any), and the phrases that mark a
# restatement. The first phrase must occur in the home page; the paragraph that holds it is the principle's
# paragraph.
PRINCIPLES = [
    {"name": "model output is evidence, not truth", "home": "METHODOLOGY.md",
     "phrases": ["evidence, not as truth", "evidence, not truth"]},
    {"name": "what \"awaiting human check\" means", "home": "docs/GLOSSARY.md",
     "phrases": ["awaiting human check. no person has checked", 'labelled "awaiting human check"']},
    {"name": "DP's Volume III text is not quoted or redistributed", "home": "METHODOLOGY.md", "fragment": "1-sources",
     "phrases": ["unpublished work in progress", "quoted or redistributed", "quote or redistribute",
                 "neither quoted nor redistributed"]},
]
SHINGLE = 6
SHARED = 8

# Check C: the one page and section whose table records the correspondence with Project Gutenberg, by date.
CORRESPONDENCE = ("errata/vol1.md", "Correspondence with Project Gutenberg")
MONTHS = (r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?"
          r"|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)")
# A month written with a capital, in full or abbreviated with or without a full stop, for the forms without a
# year: "28 November", "Dec. 2", "2 Dec", "Nov 28", "October 2026". A month in lower case ("may") is not read as
# a month there, so "these 2 may differ" is not a date.
# A slash date needs a day and a month that can be one, so a count such as "12/32/70" is not a date.
DAY = r"(?:0?[1-9]|[12]\d|3[01])"
MONTH = r"(?:0?[1-9]|1[0-2])"
NAMED = (r"(?:January|February|March|April|May|June|July|August|September|October|November|December"
         r"|(?:Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?)")
DATE = re.compile(r"(?<![\w-])(?:19|20)\d{2}-\d{2}-\d{2}(?!\d)"
                  rf"|(?i:\b\d{{1,2}}(?:st|nd|rd|th)?\s+{MONTHS}\.?,?\s+(?:19|20)\d{{2}}\b)"
                  rf"|(?i:\b{MONTHS}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?,?\s+(?:19|20)\d{{2}}\b)"
                  rf"|\b\d{{1,2}}(?:st|nd|rd|th)?\s+{NAMED}(?!\w)"                      # 28 November
                  rf"|(?<!\w){NAMED}\s+\d{{1,2}}(?:st|nd|rd|th)?(?![\d·.,]\d|\w)"        # Dec. 2, November 28th
                  rf"|(?<!\w){NAMED},?\s+(?:19|20)\d{{2}}\b"                             # October 2026
                  r"|(?<![\w-])(?:19|20)\d{2}-(?:0[1-9]|1[0-2])(?![\d-])"               # 2026-11
                  rf"|\b(?:{DAY}/{MONTH}|{MONTH}/{DAY})/(?:19|20)?\d{{2}}\b"            # 28/11/2026, 12/2/26
                  rf"|\b(?:19|20)\d{{2}}/{MONTH}/{DAY}\b")                              # 2026/12/02
ADDRESS = re.compile(r"!?\[([^]\n]*)\]\([^()\s]*\)|<https?://[^>\s]*>|https?://\S+")  # link -> its label

FENCE = re.compile(r"[ \t]*(`{3,}|~{3,})(.*)")
HEADING = re.compile(r" {0,3}#{1,6}(\s|$)")
LINK = re.compile(r"(?<!!)\[([^]\n]+)\]\(([^()\s]+)\)")  # an inline link [label](destination), not an image
CODE_SPAN = re.compile(r"(`+)(.*?)\1")


def markdown_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(d, f), root)
            if f.endswith(".md"):
                yield rel


def prose_lines(path):
    """The file's lines with fenced code blanked, so line numbers stay true. A fence closes only on a line of the
    same character, at least as long as the opener, with nothing after it."""
    out, fence = [], None
    with open(path, encoding="utf-8") as fh:
        for line in fh.read().splitlines():
            m = FENCE.fullmatch(line)
            if fence is not None:
                if m and m[1].startswith(fence) and not m[2].strip():
                    fence = None
                out.append("")
            elif m and (m[1][0] == "~" or "`" not in m[2]):
                fence = m[1]
                out.append("")
            else:
                out.append(line)
    return out


def is_date(tok):
    t = tok.strip("()[]*_`,.;:'\"")
    return (len(t) >= 10 and t[4] == "-" and t[7] == "-" and t[:4].isdigit() and t[5:7].isdigit()
            and t[8:10].isdigit() and t.startswith("20") and (len(t) == 10 or not t[10].isdigit()))


def word(tok):
    return tok.strip("()[]*_`,.;:'\"!?").lower()


def ends_sentence(tok):
    return tok.rstrip(")]*_`'\"").endswith((".", ";", ":", "!", "?"))


def ends_colon(tok):
    return tok.rstrip(")]*_`'\"").endswith(":")


def check_edit_notes(lines):
    """Yield (line_no, reason) for edit notes. Words are read across line breaks, so a wrapped note is seen."""
    toks = []  # (line_no, raw token); "." stands for a sentence break
    for n, line in enumerate(lines, 1):
        if not line.strip():
            toks.append((n, "."))
            continue
        if HEADING.match(line) or "|" in line:
            toks.append((n, "."))
        toks.extend((n, "." if t == "|" else t) for t in line.replace("|", " | ").split())  # a table cell ends a sentence
        if HEADING.match(line) or "|" in line:
            toks.append((n, "."))
    hits = {}
    for i, (n, t) in enumerate(toks):
        w = word(t)
        # An edit word may end its sentence only with a colon ("Updated: 2026-12-02"); "The rules changed." may not.
        if w in EDIT_WORDS and (not ends_sentence(t) or ends_colon(t)):
            for j in range(i + 1, min(i + 1 + WINDOW, len(toks))):
                if is_date(toks[j][1]):
                    hits.setdefault(n, f"'{w}' followed by a date")
                    break
                if ends_sentence(toks[j][1]):
                    break
            if i + 2 < len(toks) and word(toks[i + 1][1]) == "by":
                who = word(toks[i + 2][1])
                if who in ("the", "a", "an") and i + 3 < len(toks):
                    who = word(toks[i + 3][1])
                if who in WHO:
                    hits.setdefault(n, f"'{w} by {who}'")
        if is_date(t) and (not ends_sentence(t) or ends_colon(t)):
            for j in range(i + 1, min(i + 3, len(toks))):
                if word(toks[j][1]) in EDIT_WORDS:
                    hits.setdefault(n, f"a date followed by '{word(toks[j][1])}'")
                    break
                if ends_sentence(toks[j][1]):
                    break
    for n, line in enumerate(lines, 1):
        joined = " ".join((line + " " + (lines[n] if n < len(lines) else "")).lower().split())
        first = " ".join(line.lower().split())
        for p in PHRASES:
            k = joined.find(p)
            if k != -1 and k < len(first):
                hits.setdefault(n, f"'{p}'")
    return sorted(hits.items())


def cells(line):
    """The cells of a table row, without the outer pipes; an escaped pipe (\\|) does not split a cell."""
    parts = re.split(r"(?<!\\)\|", line.strip())
    if parts and parts[0] == "":
        parts.pop(0)
    if parts and parts[-1] == "":
        parts.pop()
    return [part.strip() for part in parts]


def check_dates(page, lines):
    """Yield (line_no, kind, reason) for dates outside the places check C allows, and for the retired marker."""
    def visible_text(line):
        line = ADDRESS.sub(r"\1", line)
        line = re.sub(r"(?<!\w)_{1,2}([^_\n]+?)_{1,2}(?!\w)", r"\1", line)
        return re.sub(r"\bpp?\.\s*\d{4}-\d{2}(?![\d/-])", "pages", line, flags=re.I)

    visible = [visible_text(line) for line in lines]
    correspondence = seen_section = False
    header = None
    previous = ""
    for i, line in enumerate(visible):
        n = i + 1
        if RETIRED_MARKER in lines[i]:
            yield n, "marker", f"the marker {RETIRED_MARKER} exempts nothing now; remove it"
        heading = HEADING.match(line)
        if header is not None and ("|" not in line or heading):
            header = None
            correspondence = False
        if heading:
            correspondence = (
                not seen_section
                and os.path.normpath(page) == os.path.normpath(CORRESPONDENCE[0])
                and line[heading.end():].strip().strip("#").strip() == CORRESPONDENCE[1]
            )
            seen_section |= correspondence

        row = cells(line)
        if header is None and not heading and "|" in line and n < len(lines):
            divider = cells(visible[n])
            if len(divider) == len(row) and all(re.fullmatch(r":?-+:?", s) for s in divider):
                header = row

        if header is not None:
            previous = ""
            for col, cell in enumerate(row):
                if correspondence or (col < len(header) and header[col].strip("*_`").casefold() == "measured"):
                    continue
                if re.search(r"\b[\d,]+ bytes\b", cell, re.I) and re.search(
                    r"\bsha-?256\s*[:=]?\s*`?[a-f0-9]{64}\b", cell, re.I
                ):
                    cell = re.sub(
                        r"\bLast-Modified\s*:?\s*(`?)\d{4}-\d{2}-\d{2}\b\1",
                        "", cell, count=1, flags=re.I,
                    )
                if DATE.search(cell):
                    yield n, "date", "a date in a table that may not carry one"
                    break
            continue

        prose = re.sub(r"^\s*(?:>\s*)+", "", line).strip()
        if not prose or heading or re.match(r"^(?:[-*+]|\d+[.)])\s", prose):
            previous = ""
        if re.search(r"\bpp?\.\s*$", previous, re.I):
            prose = re.sub(r"^\d{4}-\d{2}(?![\d/-])", "pages", prose)
        joined = previous + "\n" + prose
        if any(m.end() > len(previous) for m in DATE.finditer(joined)):
            yield n, "date", "a date in a heading" if heading else "a date in running text"
        previous = "" if heading else prose


def paragraphs(lines):
    """Yield (first line_no, text). A blank line, a heading, a list item or a table row starts a new paragraph."""
    start, buf = None, []
    for n, line in enumerate(lines + [""], 1):
        s = line.strip()
        new = (not s or s.startswith("#") or s.startswith("|") or s[:2] in ("- ", "* ", "+ ", "> ")
               or (s.split(" ", 1)[0][:-1].isdigit() and s.split(" ", 1)[0].endswith(".")))
        if new and buf:
            yield start, " ".join(buf)
            start, buf = None, []
        if s:
            if start is None:
                start = n
            buf.append(s)


def norm(text):
    t = text.lower().replace("’", "'").replace("“", '"').replace("”", '"')
    for c in "*_`":
        t = t.replace(c, "")
    return " ".join(t.split())


def visible(text):
    """The paragraph as a reader sees it: each inline link shown as its label."""
    return LINK.sub(r"\1", text)


def shingles(text):
    ws = [w for w in (word(t) for t in norm(text).split()) if w]
    return {tuple(ws[i:i + SHINGLE]) for i in range(len(ws) - SHINGLE + 1)}


def slug(heading):
    """GitHub's anchor for a heading: lower case, punctuation dropped, spaces as hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def links_to(text, page, p, root):
    """True if the paragraph has an inline link, outside inline code, to the principle's home (and section)."""
    prose = CODE_SPAN.sub("x", text)
    here = os.path.dirname(os.path.join(root, page))
    home = os.path.normpath(os.path.join(root, p["home"]))
    for _, target in LINK.findall(prose):
        path, _, fragment = target.partition("#")
        if path and os.path.normpath(os.path.join(here, path)) == home and fragment == p.get("fragment", ""):
            return True
    return False


def setup_error(msg):
    print(f"doc_hygiene: setup error: {msg}", file=sys.stderr)
    sys.exit(2)


def check_restated(root, pages):
    """Return (page, line_no, principle) for restatements without a link; exit 2 on a bad setup."""
    homes = []
    for p in PRINCIPLES:
        path = os.path.join(root, p["home"])
        if not os.path.exists(path):
            setup_error(f"{p['home']} (home of '{p['name']}') does not exist")
        lines = prose_lines(path)
        if "fragment" in p and p["fragment"] not in {slug(HEADING.sub("", s, count=1)) for s in lines
                                                      if HEADING.match(s)}:
            setup_error(f"{p['home']} has no heading with the anchor #{p['fragment']}, the section of '{p['name']}'; "
                        "update PRINCIPLES in this script")
        found = [t for _, t in paragraphs(lines) if p["phrases"][0] in norm(visible(t))]
        if not found:
            setup_error(f"'{p['phrases'][0]}' is not in {p['home']}, the home of '{p['name']}'; "
                        "update PRINCIPLES in this script")
        homes.append((p, shingles(visible(found[0]))))
    out = []
    for page in pages:
        for n, text in paragraphs(prose_lines(os.path.join(root, page))):
            seen = visible(text)
            t = norm(seen)
            sh = shingles(seen)
            for p, home_sh in homes:
                if os.path.normpath(page) == os.path.normpath(p["home"]):
                    continue
                need = min(SHARED, len(home_sh))
                if (any(ph in t for ph in p["phrases"]) or (need and len(sh & home_sh) >= need)) \
                        and not links_to(text, page, p, root):
                    out.append((page, n, p["name"]))
    return out


def run(root):
    """Return the findings as (page, line_no, kind, message); kind is "edit", "date", "marker" or "restated"."""
    findings = []
    pages = list(markdown_files(root))
    for page in pages:
        if page in EXEMPT_FILES:
            continue
        lines = prose_lines(os.path.join(root, page))
        for n, why in check_edit_notes(lines):
            findings.append((page, n, "edit", f"{page}:{n}: edit note ({why}); the commit message is the record"))
        for n, kind, why in check_dates(page, lines):
            findings.append((page, n, kind, f"{page}:{n}: {why}; the commit message, or CHANGELOG.md, is the record"
                             if kind == "date" else f"{page}:{n}: {why}"))
    for page, n, name in check_restated(root, pages):
        findings.append((page, n, "restated", f"{page}:{n}: restates '{name}' without a link to its home"))
    return sorted(findings)


def write_tree(root, files):
    for rel, text in files.items():
        os.makedirs(os.path.dirname(os.path.join(root, rel)) or root, exist_ok=True)
        with open(os.path.join(root, rel), "w", encoding="utf-8") as fh:
            fh.write(text)


def selftest():
    home_dp = ("DP's Volume III text is unpublished work in progress. It is not redistributed here, and no part of\n"
               "it is quoted. For Volume III this repository gives only counts, method and page numbers; findings\n"
               "go to the DP project team through DP's own process.\n")
    methodology = ("# Methodology\n\nModel output is treated as evidence, not as truth.\n\n## 1. Sources\n\n"
                   + home_dp)
    note = "Added on 2026-12-02.\n"
    files = {
        "METHODOLOGY.md": methodology,
        "docs/GLOSSARY.md": "# Glossary\n\n- **Awaiting human check.** No person has checked this row.\n",
        "CHANGELOG.md": ("- 2026-11-30: added by maintainer on 2026-11-30.\n\n"      # the root changelog: exempt
                         "- 2026-11-29: model output is evidence, not truth.\n"),     # 3: but not from check B
        "docs/CHANGELOG.md": note,                                                   # 1: not the root changelog
        ".github/PULL_REQUEST_TEMPLATE.md": note,                                    # 1: .github is checked
        ".venv/lib/pkg/README.md": note,                                             # a tool's directory: skipped
        "docs/PAGE.md": ("# Page\n\n"
                         "Added by maintainer on 2026-11-30.\n\n"                        # 3: edit note, date
                         "This rule (updated\n2026-11-29) holds.\n\n"                    # 5: wrapped note; 6: date
                         "The report was sent on 2026-11-28.\n\n"                         # 8: date, not an edit note
                         "Measured 2026-10-02 on 21 pages.\n\n"                           # 10: date in running text
                         "Moved here on 2026-10-12. <!-- dated-fact -->\n\n"              # 12: edit, date, marker
                         "2026-12-02: Updated this page.\n\n"                             # 14: date, colon, edit word
                         "Removed on 2026-12-02.\n\n"                                     # 16: 'removed'
                         "The guidelines changed. The report was sent on 2026-12-02.\n\n" # 18: date only
                         "## What changed\n\nMeasured 2026-10-02 on 21 pages.\n\n"        # 22: date only
                         "## What changed\nMeasured 2026-10-02 on 21 pages.\n\n"          # 25: date only
                         "Updated: 2026-12-02.\n"),                                       # 27: edit word, colon, date
        "docs/FENCES.md": ("# Fences\n\n"
                           "```\nAdded 2026-10-12 (maintainer).\n```\n\n"                 # 3-5: fenced
                           "````markdown\n```python\nAdded 2026-10-12 (maintainer).\n```\n````\n\n"  # 7-11: nested
                           "Added on 2026-12-01.\n\n"                                     # 13: after the nested fence
                           "````markdown\n```python\n````\n\n"                            # 15-17: an inner opener only
                           "Added on 2026-12-02.\n\n"                                     # 19: after it
                           "~~~\n```\nAdded 2026-10-12 (maintainer).\n~~~\n\n"            # 21-24: ``` inside ~~~
                           "Fixed on 2026-12-03.\n\n"                                     # 26: after it
                           "```Added on 2026-12-04 (maintainer).```\n"),                  # 28: code span, not a fence
        "docs/DATES.md": ("# Dates\n\n"
                          "## Checked on 2026-10-11\n\n"                                  # 3: a date in a heading
                          "- The check was done 11 October 2026.\n"                       # 5: day month year
                          "- Sent Oct. 11, 2026, by post.\n\n"                            # 6: month day, year
                          "See [the log](https://example.org/2026-10-11/log.html) and <https://example.org/2026-10-12/>"
                          " or https://example.org/2026-10-13/.\n\n"                     # 8: addresses, not dates
                          "| Run | Measured | Result |\n|---|---|---|\n"
                          "| first | 2026-10-02 | 48 / 53 |\n"                            # 12: a measured column
                          "| second | 48 / 53 | 2026-10-03 |\n\n"                         # 13: not a measured column
                          "| File | Identity |\n|---|---|\n"
                          f"| src.htm | Last-Modified 2026-02-13; 2,349,226 bytes; sha256 `{'a' * 64}` |\n"  # 17: identity
                          "| other.htm | Last-Modified 2026-02-14 |\n\n"                  # 18: no sha256 beside it
                          "Seed 20261004 and the 1910 first edition are not dates.\n\n"   # 20: not dates
                          "## Correspondence with Project Gutenberg\n\n"
                          "| Date | What |\n|---|---|\n"
                          "| 2026-11-28 | sent |\n"),                                      # 26: not the page allowed
        "errata/vol1.md": ("# Vol I\n\n"
                           "## Correspondence with Project Gutenberg\n\n"
                           "Sent on 2026-11-28, see below.\n\n"                          # 5: running text
                           "| Date | What |\n|---|---|\n"
                           "| 2026-11-28 | sent |\n"                                      # 9: the correspondence table
                           "| 2026-12-02 | received |\n"                                  # 10: the same
                           "| 2026-12-09 | received | Project Gutenberg's reply: the ebook is updated |\n"
                           "| 2026-12-10 | sent | Thanks for the update |\n"             # 11-12: a cell ends a sentence
                           "| 2026-12-11 | changed | the address |\n\n"                  # 13: not 'a date, changed'
                           "Another table in this section:\n\n"
                           "| Run | Result |\n|---|---|\n"
                           "| 2026-12-05 | 48 / 53 |\n\n"                                # 19: not the correspondence table
                           "## Other\n\n"
                           "| Date | What |\n|---|---|\n"
                           "| 2026-12-03 | sent |\n\n"                                    # 25: outside the section
                           "## Correspondence with Project Gutenberg\n\n"
                           "| Date | What |\n|---|---|\n"
                           "| 2026-12-04 | sent |\n"),                                    # 31: a second such section
        "docs/MORE_DATES.md": ("# More dates\n\n"
                               "Sent on 28 November and answered on Dec. 2.\n\n"          # 3: day month, month day
                               "The check was done in October 2026.\n\n"                  # 5: month year
                               "## Sent 2026-11\n\n"                                      # 7: year-month, in a heading
                               "Dated 28/11/2026, and filed as 2026/12/02.\n\n"           # 9: slash dates
                               "- On November 28th it was sent.\n\n"                      # 11: month day, a list item
                               "See ✱24·41, *24.41, p. 235 and pp. 2010-2012 of the 1910 edition, Vol. II (1912),\n"
                               "p. viii; these 2 may differ, and seed 20261005 is not a date either.\n\n"  # 13-14: none
                               "```\nSent on 28 November 2026, answered Dec. 2, in October 2026.\n```\n"),  # fenced
        "docs/SHAPES.md": ("# Shapes\n\n"
                           "## Reply received 2 Dec\n\n"                                 # 3: day, month without a stop
                           "Replied on Nov 28.\n\n"                                      # 5: month without a stop, day
                           "Replied on 12/2/26.\n\n"                                     # 7: a two-digit year
                           "Replied on _2026-12-02_.\n\n"                                # 9: in emphasis
                           "It was sent on 28\nNovember and answered.\n\n"              # 12: wrapped between lines
                           "See pp. 1910-12 and p. 1910-12.\n\n"                        # 14: page ranges, not dates
                           "Result | Measured\n---|---\n"
                           "48 / 53 | 2026-10-02\n"                                       # 18: measured, no outer pipes
                           "2026-10-03 | 48 / 53\n\n"                                    # 19: not the measured column
                           "Measured | Upstream\n---|---\n"
                           "2026-10-04 | the ebook was updated\n"                         # 23: not an edit note with
                           "2026-10-05 | sent\n\n"                                       # 24: the next row's date
                           "| Run | What was measured |\n|---|---|\n"
                           "| a | 2026-10-06 |\n\n"                                      # 28: not a column headed Measured
                           "| File | Identity |\n|---|---|\n"
                           f"| a.htm | Last-Modified 2026-02-13; 2,349,226 bytes; sha256 `{'a' * 64}` |\n"  # 32: identity
                           "| b.htm | Last-Modified 2026-02-13, sha256 pending |\n"         # 33: no size, no digest
                           f"| c.htm | Last-Modified 2026-02-13; sha256 `{'a' * 64}` |\n"  # 34: no size
                           f"| d.htm | Last-Modified 2026-02-13; 2,349,226 bytes; sha256 `{'a' * 64}`;"
                           " downloaded on 2026-12-02 |\n\n"                               # 35: a second date
                           "| Measured | Result |\n|---|---|\n"
                           "||2026-12-07|\n\n"                                            # 39: empty first cell
                           "| Result | Measured |\n|---|---|\n"
                           "||2026-12-08|\n\n"                                            # 43: the same, measured
                           "| File | Identity |\n|---|---|\n"
                           f"| e.htm | Last-Modified 2026-02-13; 2,349,226 bytes; SHA-256 `{'a' * 64}` |\n"
                           f"| f.htm | Last-Modified `2026-02-13`; 2,349,226 bytes; sha256 `{'a' * 64}` |\n"
                           f"| g.htm | Last-Modified `2026-02-13`; 2,349,226 bytes; SHA-256 `{'a' * 64}`;"
                           " downloaded `2026-12-02` |\n\n"                               # 47-49: 49 a second date
                           "See pp.\n1910-12 and p.\n1910-12.\n\n"                        # 51-53: wrapped page ranges
                           "It was sent in\n2026-12 to them.\n\n"                         # 56: wrapped, not after pp.
                           "The counts for A/B/neither were 12/32/70.\n\n"                # 58: counts, not a date
                           "Filed as 2026/12/02.\n"),                                     # 60: year first
        "docs/RESTATE.md": ("# Restatements\n\n"
                            "Here too, for Volume III this repository gives only counts, method and page numbers;\n"
                            "findings go to the DP project team through DP's own process.\n\n"       # 3: copied text
                            "Remember: model output is evidence, not truth.\n\n"                     # 6: phrase
                            "Model output is treated as evidence, not as truth ([METHODOLOGY.md](../METHODOLOGY.md)).\n\n"
                            "Unchecked rows are labelled [\"awaiting human check\"](STATUS.md).\n\n"   # 10: wrong page
                            "Unchecked rows are labelled [\"awaiting human check\"](GLOSSARY.md).\n\n"
                            "DP's text is neither quoted nor redistributed here ([§1](../METHODOLOGY.md#1-source)).\n\n"
                            "DP's text is neither quoted nor redistributed here ([§1](../METHODOLOGY.md#1-sources)).\n\n"
                            "DP's text is neither quoted nor redistributed here ([§1](../METHODOLOGY.md)).\n\n"  # 18
                            "Model output is evidence, not truth ([METHODOLOGY.md](../METHODOLOGY.md\n\n"        # 20
                            "Model output is evidence, not truth: `[METHODOLOGY.md](../METHODOLOGY.md)`.\n\n"    # 22
                            "Model output is evidence, not truth ![METHODOLOGY.md](../METHODOLOGY.md).\n\n"      # 24
                            "Model output is evidence, not truth ([METHODOLOGY.md](../METHODOLOGY.md).\n"),
    }
    with tempfile.TemporaryDirectory() as root:
        write_tree(root, files)
        got = sorted(f"{page}:{n}:{kind}" for page, n, kind, _ in run(root))

    def at(page, kind, *nums):
        return [f"{page}:{n}:{kind}" for n in nums]

    want = sorted(at("CHANGELOG.md", "restated", 3) + at(".github/PULL_REQUEST_TEMPLATE.md", "edit", 1) + at(".github/PULL_REQUEST_TEMPLATE.md", "date", 1)
                  + at("docs/CHANGELOG.md", "edit", 1) + at("docs/CHANGELOG.md", "date", 1)
                  + at("docs/PAGE.md", "edit", 3, 5, 12, 14, 16, 27)
                  + at("docs/PAGE.md", "date", 3, 6, 8, 10, 12, 14, 16, 18, 22, 25, 27)
                  + at("docs/PAGE.md", "marker", 12)
                  + at("docs/FENCES.md", "edit", 13, 19, 26, 28) + at("docs/FENCES.md", "date", 13, 19, 26, 28)
                  + at("docs/DATES.md", "date", 3, 5, 6, 13, 18, 26)
                  + at("errata/vol1.md", "date", 5, 19, 25, 31)
                  + at("docs/SHAPES.md", "date", 3, 5, 7, 9, 12, 19, 28, 33, 34, 35, 39, 49, 56, 60)
                  + at("docs/MORE_DATES.md", "date", 3, 5, 7, 9, 11)
                  + at("docs/RESTATE.md", "restated", 3, 6, 10, 14, 18, 20, 22, 24))
    if got != want:
        print("doc_hygiene selftest FAILED:")
        print(f"  expected but not found: {sorted(set(want) - set(got))}")
        print(f"  found but not expected: {sorted(set(got) - set(want))}")
        return 1
    # A principle whose section is missing from its home is a setup error (exit 2), not a clean run.
    with tempfile.TemporaryDirectory() as root:
        write_tree(root, {**files, "METHODOLOGY.md": methodology.replace("## 1. Sources", "## 1. Source")})
        err, sys.stderr = sys.stderr, io.StringIO()
        try:
            run(root)
            code = 0
        except SystemExit as e:
            code = e.code
        finally:
            sys.stderr = err
    if code != 2:
        print(f"doc_hygiene selftest FAILED: a home without the section #1-sources gave exit {code}, not 2")
        return 1
    print(f"doc_hygiene selftest: ok ({len(want)} planted findings caught; the fenced, root-CHANGELOG and"
          " tool-directory dates, dated addresses, years, seeds, proposition and page numbers, page ranges (also"
          " wrapped), slash-separated counts, the dates in a Measured column (with or without outer pipes), as a"
          " source's Last-Modified beside its size and sha256 (or SHA-256) and in the one correspondence table, an"
          " edit word in a table row's last cell, and the correctly linked restatements not flagged; a missing home"
          " section is a setup error)")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if "--root" in argv:
        root = argv[argv.index("--root") + 1]
    findings = run(root)
    for f in findings:
        print(f[3])
    print(f"doc_hygiene: {len(findings)} finding(s)" if findings else "doc_hygiene: clean")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
