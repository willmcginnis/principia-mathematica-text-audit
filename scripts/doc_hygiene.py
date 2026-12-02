#!/usr/bin/env python3
"""Documentation check for the Markdown pages of this repository. Two checks:

 A. Edit notes: a line that records when or by whom a page was edited ("added on 2026-10-04", "moved here from
    the README on 2026-10-12", "(revised 2026-10-11, ...)", "2026-12-02: updated this page", "(maintainer)",
    "last revised"). The commit history is the record of who changed what and when (CONTRIBUTING.md, "Code and
    documents"). A date that is a fact about the subject (a report sent, a check done, a measurement) is not an edit
    note; where such a line uses an edit word ("fixed on", "added on"), mark it with the marker below.
 B. Restated principles: a principle that has one home (PRINCIPLES below) stated again in another page without a
    link to that home. A paragraph counts as a restatement if its visible text (a link shown as its label) contains
    one of the principle's phrases, or if it shares enough runs of 6 words with the principle's paragraph in its
    home: 8 runs, or every run that paragraph has if it has fewer than 8. The link must be an inline link
    [label](path) to the home page, and to the home's section where PRINCIPLES names one; an image, a link inside
    inline code and an unclosed link do not count.

Exempt: the CHANGELOG.md at the root, fenced code blocks, and any line carrying the marker <!-- dated-fact -->
(check A). Every directory is checked except those in SKIP_DIRS, so Markdown under .github/ is checked too.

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

MARKER = "<!-- dated-fact -->"
SKIP_DIRS = {".git", "work", "__pycache__", "node_modules", ".venv", "venv", ".tox", ".pytest_cache",
             ".mypy_cache", ".ruff_cache"}
EXEMPT_FILES = {"CHANGELOG.md"}  # paths from the root

# Check A: words that say a page was edited. A date within WINDOW words after one of them, in the same sentence,
# is an edit note ("Fixed on 2026-10-04:"); so is one of them right after a date ("(2026-10-12, moved)",
# "2026-12-02: updated"). A blank line, a heading and a marked line end a sentence.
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

FENCE = re.compile(r"[ \t]*(`{3,}|~{3,})(.*)")
HEADING = re.compile(r" {0,3}#{1,6}(\s|$)")
LINK = re.compile(r"(?<!!)\[([^]\n]+)\]\(([^()\s]+)\)")  # an inline link [label](destination), not an image
CODE_SPAN = re.compile(r"(`+)(.*?)\1")


def markdown_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(d, f), root)
            if f.endswith(".md") and rel not in EXEMPT_FILES:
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
        if not line.strip() or MARKER in line:
            toks.append((n, "."))
            continue
        if HEADING.match(line):
            toks.append((n, "."))
        toks.extend((n, t) for t in line.split())
        if HEADING.match(line):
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
        if MARKER in line:
            continue
        joined = " ".join((line + " " + (lines[n] if n < len(lines) else "")).lower().split())
        first = " ".join(line.lower().split())
        for p in PHRASES:
            k = joined.find(p)
            if k != -1 and k < len(first):
                hits.setdefault(n, f"'{p}'")
    return sorted(hits.items())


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
    findings = []
    pages = list(markdown_files(root))
    for page in pages:
        for n, why in check_edit_notes(prose_lines(os.path.join(root, page))):
            findings.append(f"{page}:{n}: edit note ({why}); the commit message is the record")
    for page, n, name in check_restated(root, pages):
        findings.append(f"{page}:{n}: restates '{name}' without a link to its home")
    return findings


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
        "CHANGELOG.md": "- 2026-11-30: added by maintainer on 2026-11-30.\n",        # the root changelog: exempt
        "docs/CHANGELOG.md": note,                                                   # 1: not the root changelog
        ".github/PULL_REQUEST_TEMPLATE.md": note,                                    # 1: .github is checked
        ".venv/lib/pkg/README.md": note,                                             # a tool's directory: skipped
        "docs/PAGE.md": ("# Page\n\n"
                         "Added by maintainer on 2026-11-30.\n\n"                        # 3: edit note
                         "This rule (updated\n2026-11-29) holds.\n\n"                     # 5: wrapped note
                         "The report was sent on 2026-11-28.\n\n"                         # 8: a fact
                         "Measured 2026-10-02 on 21 pages.\n\n"                           # 10: a fact
                         "Moved here on 2026-10-12. <!-- dated-fact -->\n\n"              # 12: marked
                         "2026-12-02: Updated this page.\n\n"                             # 14: date, colon, edit word
                         "Removed on 2026-12-02.\n\n"                                     # 16: 'removed'
                         "The guidelines changed. The report was sent on 2026-12-02.\n\n" # 18: a fact after a sentence
                         "## What changed\n\nMeasured 2026-10-02 on 21 pages.\n\n"        # 20, 22: heading, then a fact
                         "## What changed\nMeasured 2026-10-02 on 21 pages.\n\n"          # 24, 25: the same, no blank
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
        got = sorted(f.split(" ", 1)[0] for f in run(root))
    want = sorted([".github/PULL_REQUEST_TEMPLATE.md:1:", "docs/CHANGELOG.md:1:",
                   "docs/PAGE.md:3:", "docs/PAGE.md:5:", "docs/PAGE.md:14:", "docs/PAGE.md:16:", "docs/PAGE.md:27:",
                   "docs/FENCES.md:13:", "docs/FENCES.md:19:", "docs/FENCES.md:26:", "docs/FENCES.md:28:",
                   "docs/RESTATE.md:3:", "docs/RESTATE.md:6:", "docs/RESTATE.md:10:", "docs/RESTATE.md:14:",
                   "docs/RESTATE.md:18:", "docs/RESTATE.md:20:", "docs/RESTATE.md:22:", "docs/RESTATE.md:24:"])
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
    print(f"doc_hygiene selftest: ok ({len(want)} planted findings caught; the sent, measured, marked, fenced,"
          " root-CHANGELOG and tool-directory dates and the correctly linked restatements not flagged; a missing"
          " home section is a setup error)")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if "--root" in argv:
        root = argv[argv.index("--root") + 1]
    findings = run(root)
    for f in findings:
        print(f)
    print(f"doc_hygiene: {len(findings)} finding(s)" if findings else "doc_hygiene: clean")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
