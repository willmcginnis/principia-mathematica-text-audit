#!/usr/bin/env python3
"""Documentation check for the Markdown pages of this repository. Two checks:

 A. Edit notes: a line that records when or by whom a page was edited ("added on 2026-10-04", "moved here from
    the README on 2026-10-12", "(revised 2026-10-11, ...)", "(maintainer)", "last revised"). The commit history is
    the record of who changed what and when (CONTRIBUTING.md, "Code and documents"). A date that is a fact about
    the subject (a report sent, a check done, a measurement) is not an edit note; where such a line uses an edit word ("fixed on", "added on"), mark it with the marker below.
 B. Restated principles: a principle that has one home (PRINCIPLES below) stated again in another page without a
    link to that home. A paragraph counts as a restatement if it contains one of the principle's phrases, or if it
    shares 8 or more runs of 6 words with the principle's paragraph in its home.

Exempt: CHANGELOG.md, fenced code blocks, and any line carrying the marker <!-- dated-fact --> (check A).

Usage: python3 scripts/doc_hygiene.py [--root DIR]   exit 0 clean, 1 findings, 2 setup error
       python3 scripts/doc_hygiene.py --selftest     plants each kind of finding in a scratch tree and checks the
                                                     result; exit 0 if the checker behaves, 1 if not
Standard library only.
"""
import os
import sys
import tempfile

MARKER = "<!-- dated-fact -->"
SKIP_DIRS = {".git", "work", "__pycache__", "node_modules"}
EXEMPT_FILES = {"CHANGELOG.md"}

# Check A: words that say a page was edited. A date within WINDOW words after one of them, in the same sentence,
# is an edit note ("Fixed on 2026-10-04:"); so is one of them right after a date ("(2026-10-12, moved)").
EDIT_WORDS = {"added", "updated", "revised", "edited", "moved", "amended", "rewritten", "reworded", "renamed",
              "fixed", "changed", "introduced", "inserted", "reworked", "rewrote", "copied"}
WINDOW = 8
WHO = {"maintainer", "will", "author", "claude"}  # "added by the maintainer", with or without a date
PHRASES = ["(maintainer)", "at will's request", "last revised", "last updated", "last edited", "last modified",
           "last changed"]

# Check B: each principle's home and the phrases that mark a restatement. The first phrase must occur in the home
# page; the paragraph that holds it is the principle's paragraph.
PRINCIPLES = [
    {"name": "model output is evidence, not truth", "home": "METHODOLOGY.md",
     "phrases": ["evidence, not as truth", "evidence, not truth"]},
    {"name": "what \"awaiting human check\" means", "home": "docs/GLOSSARY.md",
     "phrases": ["awaiting human check. no person has checked", 'labelled "awaiting human check"']},
    {"name": "DP's Volume III text is not quoted or redistributed", "home": "METHODOLOGY.md",
     "phrases": ["unpublished work in progress", "quoted or redistributed", "quote or redistribute"]},
]
SHINGLE = 6
SHARED = 8


def markdown_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS and not x.startswith("."))
        for f in sorted(files):
            if f.endswith(".md") and f not in EXEMPT_FILES:
                yield os.path.relpath(os.path.join(d, f), root)


def prose_lines(path):
    """The file's lines with fenced code blanked, so line numbers stay true."""
    out, fence = [], None
    with open(path, encoding="utf-8") as fh:
        for line in fh.read().splitlines():
            s = line.lstrip()
            if fence is None and (s.startswith("```") or s.startswith("~~~")):
                fence = s[:3]
                out.append("")
            elif fence is not None:
                if s.startswith(fence):
                    fence = None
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


def check_edit_notes(lines):
    """Yield (line_no, reason) for edit notes. Words are read across line breaks, so a wrapped note is seen."""
    toks = []  # (line_no, raw token)
    for n, line in enumerate(lines, 1):
        if MARKER in line:
            continue
        toks.extend((n, t) for t in line.split())
    hits = {}
    for i, (n, t) in enumerate(toks):
        w = word(t)
        if w in EDIT_WORDS:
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
        if is_date(t) and not ends_sentence(t):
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


def shingles(text):
    ws = [w for w in (word(t) for t in norm(text).split()) if w]
    return {tuple(ws[i:i + SHINGLE]) for i in range(len(ws) - SHINGLE + 1)}


def links_to(text, page, home, root):
    """True if the paragraph has a relative Markdown link whose target is the home page."""
    k = 0
    while True:
        k = text.find("](", k)
        if k == -1:
            return False
        end = text.find(")", k + 2)
        target = text[k + 2:end if end != -1 else len(text)].split("#", 1)[0].strip()
        k += 2
        if target and "://" not in target:
            here = os.path.dirname(os.path.join(root, page))
            if os.path.normpath(os.path.join(here, target)) == os.path.normpath(os.path.join(root, home)):
                return True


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
        found = [t for _, t in paragraphs(prose_lines(path)) if p["phrases"][0] in norm(t)]
        if not found:
            setup_error(f"'{p['phrases'][0]}' is not in {p['home']}, the home of '{p['name']}'; "
                        "update PRINCIPLES in this script")
        homes.append((p, shingles(found[0])))
    out = []
    for page in pages:
        for n, text in paragraphs(prose_lines(os.path.join(root, page))):
            t = norm(text)
            sh = shingles(text)
            for p, home_sh in homes:
                if os.path.normpath(page) == os.path.normpath(p["home"]):
                    continue
                need = min(SHARED, len(home_sh))
                if (any(ph in t for ph in p["phrases"]) or (need and len(sh & home_sh) >= need)) \
                        and not links_to(text, page, p["home"], root):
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


def selftest():
    home_dp = ("DP's Volume III text is unpublished work in progress. It is not redistributed here, and no part of\n"
               "it is quoted. For Volume III this repository gives only counts, method and page numbers; findings\n"
               "go to the DP project team through DP's own process.\n")
    files = {
        "METHODOLOGY.md": "# Methodology\n\nModel output is treated as evidence, not as truth.\n\n" + home_dp,
        "docs/GLOSSARY.md": "# Glossary\n\n- **Awaiting human check.** No person has checked this row.\n",
        "CHANGELOG.md": "- 2026-11-30: added by maintainer on 2026-11-30.\n",
        "docs/PAGE.md": ("# Page\n\n"
                         "Added by maintainer on 2026-11-30.\n\n"                        # line 3: edit note
                         "This rule (updated\n2026-11-29) holds.\n\n"                     # line 5: wrapped note
                         "The report was sent on 2026-11-28.\n\n"                         # 8: a fact
                         "Measured 2026-10-02 on 21 pages.\n\n"                           # 10: a fact
                         "Moved here on 2026-10-12. <!-- dated-fact -->\n\n"              # 12: marked
                         "```\nAdded 2026-10-12 (maintainer).\n```\n\n"                   # 14-16: fenced
                         "Here too, for Volume III this repository gives only counts, method and page numbers;\n"
                         "findings go to the DP project team through DP's own process.\n\n"   # 18: copied text
                         "Remember: model output is evidence, not truth.\n\n"              # 21: restated phrase
                         "Model output is treated as evidence, not as truth ([METHODOLOGY.md](../METHODOLOGY.md)).\n"),
    }
    with tempfile.TemporaryDirectory() as root:
        for rel, text in files.items():
            os.makedirs(os.path.dirname(os.path.join(root, rel)) or root, exist_ok=True)
            with open(os.path.join(root, rel), "w", encoding="utf-8") as fh:
                fh.write(text)
        got = sorted(f.split(" ", 1)[0] for f in run(root))
    want = ["docs/PAGE.md:18:", "docs/PAGE.md:21:", "docs/PAGE.md:3:", "docs/PAGE.md:5:"]
    if got != want:
        print(f"doc_hygiene selftest FAILED: expected findings at {want}, got {got}")
        return 1
    print("doc_hygiene selftest: ok (2 edit notes and 2 restatements caught; the sent, measured, marked, fenced"
          " and CHANGELOG dates and the linked restatement not flagged)")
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
