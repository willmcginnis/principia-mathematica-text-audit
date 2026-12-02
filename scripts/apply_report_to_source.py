#!/usr/bin/env python3
"""Apply the Vol I final report (errata/vol1.md, section 2) to Project Gutenberg's 78050-src.htm.

Usage: python3 scripts/apply_report_to_source.py 78050-src.htm OUT.htm [errata/vol1.md]

78050-src.htm is the MathJax source file of EBook #78050, in the ebook's 78050-src folder under "more files".
It is not in this repository; download it from Project Gutenberg or a mirror. The copy this was run on is
2,349,226 bytes, sha256 f9e000e6e66bcd865d03ad41bbf7cbc74618678eceb6af0fb113c3df51e0200a (Last-Modified
2026-02-13 on the mirror it was fetched from); with it, OUT.htm has sha256
181e3476ceabadb18a8869c353825d796c21ced1f7db31b3b79f6f956c051997 and differs from it in 107 lines
(errata/vol1-source-changes.diff).

The report's entries are read from the fenced block in section 2 of errata/vol1.md:
    N. *X·Y, p. P, images/K.svg
    <context line, copied from 78050-src.htm>
    <old> ==> <new>
For each entry, in order, the context line must occur exactly once in the file and <old> exactly once in the
context line; <old> is replaced by <new> inside that one occurrence. The file is read and written with its line
endings kept. If any entry does not apply exactly once, the script stops and writes nothing.

Entries 19, 20 and 73 need one more character removed (errata/vol1.md, "Correction of 2026-12-02"). In
78050-src.htm the closing bracket of those three formulas stands just after the formula, as HTML text, for
example "\\beta\\))</p>". The report's replacement puts a bracket inside the formula and does not say to remove
the one after it, so applied as written the page would show two. For those entries the script also removes the
bracket after the formula, and stops if the line does not have that shape."""
import os
import sys

BRACKET_AFTER_FORMULA = (19, 20, 73)
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def report_entries(page):
    section = page.split("\n## 2. The final report", 1)[1]
    block = section.split("\n```text\n", 1)[1].split("\n```\n", 1)[0]
    body = "1. " + block.split("\n\n1. ", 1)[1].split("\n\nThank you", 1)[0]
    entries = []
    for part in body.split("\n\n"):
        lines = part.split("\n")
        number = int(lines[0].split(". ", 1)[0])
        old, new = lines[2].split(" ==> ")
        entries.append((number, lines[0].split(". ", 1)[1], lines[1], old, new))
    if [e[0] for e in entries] != list(range(1, len(entries) + 1)):
        sys.exit("the report's entry numbers are not 1..N in order")
    return entries


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__.split("\n\n")[1])
    source_path, out_path = sys.argv[1:3]
    page_path = sys.argv[3] if len(sys.argv) == 4 else os.path.join(HERE, "errata", "vol1.md")
    entries = report_entries(open(page_path, encoding="utf-8").read())
    text = open(source_path, encoding="utf-8", newline="").read()
    for number, locator, context, old, new in entries:
        if text.count(context) != 1:
            sys.exit(f"entry {number}: the context line occurs {text.count(context)} times, expected 1; nothing written")
        if context.count(old) != 1 or old == new:
            sys.exit(f"entry {number}: the old text does not occur exactly once in its context line; nothing written")
        start = text.index(context)
        changed = context.replace(old, new)
        text = text[:start] + changed + text[start + len(context):]
        note = ""
        if number in BRACKET_AFTER_FORMULA:
            end = min(i for i in (text.find("\r", start), text.find("\n", start)) if i != -1)
            line = text[start:end]
            if not line.endswith(")\\))</p>"):
                sys.exit(f"entry {number}: no bracket after the formula (line ends {line[-12:]!r}); nothing written")
            text = text[:start] + line[: -len(")</p>")] + "</p>" + text[end:]
            note = "  (bracket after the formula removed)"
        print(f"applied {number:3d}  {locator}{note}")
    open(out_path, "w", encoding="utf-8", newline="").write(text)
    print(f"{len(entries)} of {len(entries)} entries applied; wrote {out_path}")


if __name__ == "__main__":
    main()
