# Maintaining these pages

[← back to the README](../README.md)

Notes for whoever updates this repository. They say which files an update touches, so that the README stays a
front page that rarely moves and the pages under `docs/` and `errata/` carry the detail.

## Where the figures live

[data/audit.json](../data/audit.json) holds every figure that the generated texts, tables and charts show, once. Each
figure says what it is and where it comes from, by its kind:

- **counted**: counted from a file in this repository, named in its `from` (the errata lists in
  [errata/vol1.md](../errata/vol1.md), [errata/vol1-additions/](../errata/vol1-additions/README.md) and
  [errata/vol2.md](../errata/vol2.md), the table of [items shown at another
  place](HUMAN_REVIEW.md#items-shown-at-another-place), and the diff in `errata/vol1-source-changes.diff`);
  `tools/render.py --check` counts it again.
- **sum** and **difference**: computed from other figures, named in its `of`; checked.
- **copied**: copied from the source named in its `from`, without being recounted or recomputed. For copied sources
  written as `PAGE.md, description`, the check looks for the number anywhere outside generated regions on that page.
  It does not verify its meaning or the cited section. The scoring of the human check is in the private source
  repository, and nothing here checks it. A table made from the data file is no source for a figure in it.

A figure may also name, in `check_sum_of`, figures whose sum it must equal; that is checked too.

## A routine update

A routine update is a new or changed count, a row whose status changes, a list that grows: anything that changes
a figure or a detail without being a major milestone (below). It touches:

- the list or page whose subject changed: an errata list, the details by volume in [STATUS.md](STATUS.md),
  [HUMAN_REVIEW.md](HUMAN_REVIEW.md), [METHODOLOGY.md](../METHODOLOGY.md);
- `data/audit.json`, for every figure that changed;
- the generated files, by running `python3 tools/render.py` and committing what it writes;
- [CHANGELOG.md](../CHANGELOG.md).

It does not edit the README's tables by hand. The README's summary, status table and precision line are generated, so
a changed figure that they show reaches the README through `tools/render.py`. A few figures in the README's prose
are written by hand (see [The generated regions](#the-generated-regions)); update those with the data file.
Otherwise the README changes only at a major milestone.

**An entry added after the Vol I report** goes on [errata/vol1-additions/](../errata/vol1-additions/README.md), with
its number, and in that folder's `changes.diff`. `tools/render.py --check` fails until `vol1_added` and
`vol1_added_transcription` (or `vol1_added_published`) in `data/audit.json` have the new count. These places state the
count by hand and are not checked: the additions page itself, the details by volume in [STATUS.md](STATUS.md),
[METHODOLOGY.md](../METHODOLOGY.md), [errata/README.md](../errata/README.md), [errata/vol1.md](../errata/vol1.md), the
README in `errata/vol1-corrected-source/`, [scripts/README.md](../scripts/README.md) and
`scripts/apply_report_to_source.py`, which stops if its own count is not the page's.
`scripts/apply_report_to_source.py --check-diffs`, for `errata/vol1-source-changes.diff` and that `changes.diff`,
checks that reversing the first diff's line replacements recovers the original file and that the second diff's
replacements reproduce entries 108–434. It does not check entries 1–107 against their page or validate hunk lengths.

**A new human check.** Before the first question is asked, compare every picture and box with the page and the proposition
it is for. In the first check 15 of 224 were at another place, and nothing in the programs noticed. `errata/vol1.md` marks
such an entry with a status that has the words "misplaced picture", which `tools/render.py` counts.

Before committing, these must pass (the workflow in `.github/workflows/check.yml` runs all five on every push and
pull request):

```
python3 tools/render.py --selftest
python3 tools/render.py --check
python3 scripts/doc_hygiene.py --selftest
python3 scripts/doc_hygiene.py
python3 scripts/apply_report_to_source.py --check-diffs
```

## A major milestone

The README's hand-written text changes when a report goes upstream or is answered, when a volume's human check
starts or is completed, when a volume or digital text is added, or when the method changes in a way the README's
"How it works" describes.

## The generated regions

Each region is delimited by `<!-- generated:NAME:start -->` and `<!-- generated:NAME:end -->`:

| Page | Regions |
|---|---|
| `README.md` | `readme-summary` (what has been sent and what waits), `readme-status` (the status table), `readme-precision` (the all-volumes precision line) |
| `docs/STATUS.md` | `status-table` (status at a glance), `chart-lists` and `lists-table` (where each list stands) |
| `docs/HUMAN_REVIEW.md` | `chart-precision` and `precision-table` (the results) |

`tools/render.py --check` fails if any region, or any chart file, differs from what the data gives, so a count edited
by hand inside a region fails it, and so does a data file nobody re-rendered. It also fails if a counted figure
differs from what it counts in the errata files, or a sum does not add up; `tools/render.py` then writes nothing. The
sentences of the README's summary and precision line, the headers, labels and cells of the two status tables, the
volume names and list names, and two columns of the results table (population and expected real differences) are in
the data file, with each number written as `{name}`, the name of a figure: a number written straight into them is
refused, at either end of an interval too. The fixed headings are in `tools/render.py`, except for the lists table's
status columns, whose headings are in `tools/charts.py`. The titles, legends and alternative texts of the charts are
there too. A region missing, repeated or on another page, a marker inside a region, an unknown or unused figure and a
chart file the data does not draw stop the run (exit 2, nothing written).

Text outside the regions is hand-written. Beyond looking for each copied number on its page, nothing checks it against
the data. The details by volume in [STATUS.md](STATUS.md), the prose of [HUMAN_REVIEW.md](HUMAN_REVIEW.md),
[METHODOLOGY.md](../METHODOLOGY.md), the README's prose and the errata lists still state some of these figures by
hand: update them with the data file. `tools/render.py` only reads the errata files; it never writes them.

## The charts

Two charts, each drawn twice in `docs/charts/` (`NAME-light.svg` and `NAME-dark.svg`) and shown through a `<picture>`
element, so that each of GitHub's themes gets its own: `lists` (where each list stands, on [STATUS.md](STATUS.md)) and
`precision` (the precision in the human sample, on [HUMAN_REVIEW.md](HUMAN_REVIEW.md)). Every figure in a chart is
also in the table beside it, and the alternative text is generated from the same data. A part too narrow for its
number has it after the bar, beside a square of its colour. `tools/charts.py` draws them, with the palette of the
companion Lean repository's charts. Each colour has one meaning:

| Colour | Meaning |
|---|---|
| violet | sent upstream, after a person confirmed each row |
| pink | sent upstream, though the reviewer had been shown another place than the row's |
| green | confirmed by a person, not sent yet |
| orange | checked by a person one by one, not confirmed (held or removed) |
| blue | covered by the blind precision sample; and the precision estimate for those rows |
| gray | read by AI models, awaiting human check |
| pale gray | set aside by the pipeline, with a reason |
