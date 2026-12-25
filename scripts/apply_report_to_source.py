#!/usr/bin/env python3
"""Apply the Vol I final report (errata/vol1.md, section 2) to Project Gutenberg's 78050-src.htm and, if asked, the
327 entries added after it (errata/vol1-additions/README.md).

Usage: python3 scripts/apply_report_to_source.py [--with-additions] 78050-src.htm OUT.htm
       python3 scripts/apply_report_to_source.py --check-diffs

78050-src.htm is the MathJax source file of EBook #78050, in the ebook's 78050-src folder under "more files".
It is not in this repository; download it from Project Gutenberg or a mirror. The copy this was run on is
2,349,226 bytes, sha256 f9e000e6e66bcd865d03ad41bbf7cbc74618678eceb6af0fb113c3df51e0200a (Last-Modified
2026-02-13 on the mirror it was fetched from); with it, OUT.htm has sha256
181e3476ceabadb18a8869c353825d796c21ced1f7db31b3b79f6f956c051997 and differs from it in 107 lines
(errata/vol1-source-changes.diff). That is the corrected file sent to Project Gutenberg,
errata/vol1-corrected-source/78050-src.htm.

With --with-additions, entries 108 to 434 are applied as well. They have not been sent. OUT.htm then has sha256
9636529b27e2164cae212df0b8d27de5c853da72c6f341f69f3efe1e2ced46fb and differs from the file that was sent in 324 lines
(errata/vol1-additions/changes.diff).

--check-diffs needs no download and writes nothing. Starting from the corrected file that was sent, which is in this
repository, it checks that reversing the line replacements of errata/vol1-source-changes.diff recovers the original
file and that the replacements of errata/vol1-additions/changes.diff reproduce entries 108 to 434; if not, it exits 1.
It does not check entries 1 to 107 against their page or validate hunk lengths.

The report's entries are read from the fenced block in section 2 of errata/vol1.md, and the additions from the fenced
blocks marked "text" in errata/vol1-additions/README.md:
    N. *X·Y, p. P, images/K.svg
    <context line, copied from 78050-src.htm>
    <old> ==> <new>
For each entry, in order, the context line must occur exactly once in the file and <old> exactly once in the
context line; <old> is replaced by <new> inside that one occurrence. The file is read and written as bytes, so its
line endings are kept. The script runs only on the exact file named above: if the source file's sha256 differs (a
newer, partly corrected or cut-off copy), if the report does not have entries 1 to 107, if any entry does not apply
exactly once, or if entries 1 to 107 do not give the file that was sent, it stops and writes nothing. With
--with-additions it also needs entries 108 to 434. The output is written to a temporary file and renamed.

Entries 19, 20 and 73 need one more character removed (errata/vol1.md, "Entries 19, 20 and 73"). In
78050-src.htm the closing bracket of those three formulas stands just after the formula, as HTML text, for
example "\\beta\\))</p>". The report's replacement puts a bracket inside the formula and does not say to remove
the one after it, so applied as written the page would show two. For those entries the script also removes the
bracket after the formula, and stops if the line does not have that shape."""
import hashlib
import os
import re
import sys
import tempfile

BRACKET_AFTER_FORMULA = (19, 20, 73)
ENTRIES = 107  # in the report
ADDITIONS = 327  # added after it
SOURCE_SHA256 = "f9e000e6e66bcd865d03ad41bbf7cbc74618678eceb6af0fb113c3df51e0200a"
SENT_SHA256 = "181e3476ceabadb18a8869c353825d796c21ced1f7db31b3b79f6f956c051997"  # entries 1 to 107 applied
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse(body, first, last):
    entries = []
    for part in body.split("\n\n"):
        lines = part.split("\n")
        number = int(lines[0].split(". ", 1)[0])
        old, new = lines[2].split(" ==> ")
        entries.append((number, lines[0].split(". ", 1)[1], lines[1], old, new))
    entries.sort(key=lambda e: e[0])
    if [e[0] for e in entries] != list(range(first, last + 1)):
        sys.exit(f"expected entries {first} to {last}; nothing written")
    return entries


def text_blocks(page):
    return [part.split("\n```\n", 1)[0] for part in page.split("\n```text\n")[1:]]


def report_entries():
    with open(os.path.join(HERE, "errata", "vol1.md"), encoding="utf-8") as page:
        block = text_blocks(page.read().split("\n## 2. The final report", 1)[1])[0]
    return parse("1. " + block.split("\n\n1. ", 1)[1].split("\n\nThank you", 1)[0], 1, ENTRIES)


def added_entries():
    with open(os.path.join(HERE, "errata", "vol1-additions", "README.md"), encoding="utf-8") as page:
        return parse("\n\n".join(text_blocks(page.read())), ENTRIES + 1, ENTRIES + ADDITIONS)


def apply_diff(text, diff, back=False):
    """The text with a diff of whole changed lines, no context (as diff -U0 writes it), put in or taken back out;
    None if it does not fit."""
    lines = text.splitlines(keepends=True)
    hunks = re.split(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@.*\n", diff, flags=re.M)
    if len(hunks) < 4:
        return None
    for i in range(1, len(hunks), 3):
        old = [s[1:] for s in hunks[i + 2].splitlines(keepends=True) if s.startswith("-")]
        new = [s[1:] for s in hunks[i + 2].splitlines(keepends=True) if s.startswith("+")]
        at = int(hunks[i]) - 1
        if back:
            old, new, at = new, old, int(hunks[i + 1]) - 1
        if len(old) != len(new) or not old or lines[at:at + len(old)] != old:
            return None
        lines[at:at + len(old)] = new
    return "".join(lines)


def read_text(*parts):
    with open(os.path.join(HERE, "errata", *parts), "rb") as page:
        return page.read().decode("utf-8")


def check_diffs():
    sent = read_text("vol1-corrected-source", "78050-src.htm")
    if hashlib.sha256(sent.encode("utf-8")).hexdigest() != SENT_SHA256:
        sys.exit("errata/vol1-corrected-source/78050-src.htm is not the file that was sent")
    original = apply_diff(sent, read_text("vol1-source-changes.diff"), back=True)
    if original is None or hashlib.sha256(original.encode("utf-8")).hexdigest() != SOURCE_SHA256:
        sys.exit("errata/vol1-source-changes.diff does not lead from the original 78050-src.htm to the file that was sent")
    text = sent
    for number, _, context, old, new in added_entries():
        if text.count(context) != 1 or context.count(old) != 1 or old == new:
            sys.exit(f"entry {number} does not apply exactly once to the file that was sent")
        text = text.replace(context, context.replace(old, new))
    if apply_diff(sent, read_text("vol1-additions", "changes.diff")) != text:
        sys.exit("errata/vol1-additions/changes.diff does not give the same file as the entries on "
                 "errata/vol1-additions/README.md")
    print("errata/vol1-source-changes.diff leads back to the original file; errata/vol1-additions/changes.diff "
          "reproduces entries 108 to 434")


def main():
    args = sys.argv[1:]
    if args == ["--check-diffs"]:
        return check_diffs()
    with_additions = "--with-additions" in args
    if with_additions:
        args.remove("--with-additions")
    if len(args) != 2 or any(a.startswith("--") for a in args):
        sys.exit(__doc__.split("\n\n")[1])
    source_path, out_path = args
    entries = report_entries() + (added_entries() if with_additions else [])
    raw = open(source_path, "rb").read()
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        sys.exit("the source file is not the 78050-src.htm this report was made against "
                 f"(sha256 {SOURCE_SHA256}); nothing written")
    text = raw.decode("utf-8")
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
        if number == ENTRIES and hashlib.sha256(text.encode("utf-8")).hexdigest() != SENT_SHA256:
            sys.exit(f"entries 1 to {ENTRIES} do not give the file that was sent; nothing written")
    folder = os.path.dirname(os.path.abspath(out_path))
    handle, temporary = tempfile.mkstemp(dir=folder, prefix=".apply-report-")
    try:
        with os.fdopen(handle, "wb") as output:
            output.write(text.encode("utf-8"))
        os.replace(temporary, out_path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    print(f"{len(entries)} of {len(entries)} entries applied; wrote {out_path}")


if __name__ == "__main__":
    main()
