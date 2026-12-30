# Contributing

Thank you for helping. The digital texts checked here are careful work by Project Gutenberg and the
Distributed Proofreaders (DP) volunteers; every report is offered as a contribution to that work, not as a
criticism of it.

## Reporting a discrepancy

If you think a row here is wrong, or you have found a discrepancy between a digital text and the printed book,
please open an issue. It helps if the issue gives:

- the volume and the text: Gutenberg #78050 (Vol I) or #78255 (Vol II), with the ebook version or date if
  you know it;
- the printed page, and the proposition number (✱N·M) if there is one;
- where the page is in the scan you used (for example the scan image number; see
  [METHODOLOGY §1](METHODOLOGY.md#1-sources) for the scans and their page offsets);
- what the digital text has and what the print has, with a few words of context;
- if you are disputing or confirming a row listed here, its entry or row number in
  [errata/vol1.md](errata/vol1.md) or [errata/vol2.md](errata/vol2.md).

A crop or screenshot of the printed line is welcome. Please judge against the scan, not against what the
mathematics should say: PM's own slips are part of the print. Where Whitehead and Russell published a
correction, compare the ebook with that correction too. If its wording can be read in two ways, or it
looks mistaken, say so, as is done for
[✱14·111](errata/vol1-additions/README.md#left-out-the-erratum-for-14111).

## How entries are checked

Model output is treated as evidence, not as truth ([METHODOLOGY.md](METHODOLOGY.md)). An errata entry is to be checked
against the scan by a person before it is submitted upstream (in the Vol I report, for six of the 107 the person was
[shown another place](docs/HUMAN_REVIEW.md#items-shown-at-another-place)), and anything that no person has checked yet
is labelled ["awaiting human check"](docs/GLOSSARY.md). A report from an issue goes through the same check before it
is added to a list or sent anywhere. Will McGinnis sends the reports, so please do not send reports to Project
Gutenberg or DP on this project's behalf.

## No unposted Distributed Proofreaders text

For Volume III, this repository gives counts, methods and page numbers. DP's text is unpublished and is neither
quoted nor redistributed here ([METHODOLOGY §1](METHODOLOGY.md#1-sources)). Please do the same: do not paste DP's unposted text into issues or pull requests. For
Vol III, the printed page and a description of the difference are enough.

## Code and documents

The scripts are under the [MIT License](LICENSE); documentation and data are released under
[CC0 1.0](LICENSE-DOCS). By contributing, you agree that your contribution is released under the same terms.

Pages state the current fact or rule. Who changed what, and when, goes in the commit message, and in
[CHANGELOG.md](CHANGELOG.md) when a reader would notice the change, for example when a figure, claim, status or link destination changes, or a page, file or check is added, moved or removed.
No page outside CHANGELOG.md carries a date in a heading or in running text. A table cell may carry a date in the
correspondence table on [errata/vol1.md](errata/vol1.md), in a column headed "Measured", or as a source file's
Last-Modified date alongside its byte size and SHA-256 digest. A page range, such as "pp. 1910-12", is not a date.
A year alone, such as an edition's year, is not a date. When a page or section moves, links to it are
updated, and nothing stays behind where it was.
[`scripts/doc_hygiene.py`](scripts/doc_hygiene.py) checks the pages for notes recording an edit, for dates outside
those tables and for a principle stated away from its home without a link to it; it runs on every push and pull
request.
The README's summary, the status tables, the precision table and the charts are generated from [data/audit.json](data/audit.json) by
[`tools/render.py`](tools/render.py), whose `--check` also runs on every push and pull request: change a figure
there, not in the table ([docs/MAINTAINING.md](docs/MAINTAINING.md)).

For the Lean formalization, see the
[principia-mathematica-lean](https://github.com/willmcginnis/principia-mathematica-lean) repository.
