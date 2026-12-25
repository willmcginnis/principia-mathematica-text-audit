# Maintaining these pages

[← back to the README](../README.md)

Notes for whoever updates this repository. They say which files an update touches, so that the README stays a
front page that rarely moves and the pages under `docs/` and `errata/` carry the detail.

## Where the figures live

[data/audit.json](../data/audit.json) holds every figure that the generated tables and charts show, once. Each
figure says what it is and where it comes from, by its kind:

- **counted**: counted from a file in this repository, named in its `from` (the errata lists in
  [errata/vol1.md](../errata/vol1.md), [errata/vol1-additions/](../errata/vol1-additions/README.md) and
  [errata/vol2.md](../errata/vol2.md), and the diff in `errata/vol1-source-changes.diff`);
  `tools/render.py --check` counts it again.
- **sum** and **difference**: computed from other figures, named in its `of`; checked.
- **copied**: copied from the page named in its `from`. The renderer uses the published value without
  independently recounting or recomputing it.

A figure may also name, in `check_sum_of`, figures whose sum it must equal; that is checked too.

## A routine update

A routine update is a new or changed count, a row whose status changes, a list that grows: anything that changes
a figure or a detail without being a major milestone (below). It touches:

- the list or page whose subject changed: an errata list, the details by volume in [STATUS.md](STATUS.md),
  [HUMAN_REVIEW.md](HUMAN_REVIEW.md), [METHODOLOGY.md](../METHODOLOGY.md);
- `data/audit.json`, for every figure that changed;
- the generated files, by running `python3 tools/render.py` and committing what it writes;
- [CHANGELOG.md](../CHANGELOG.md).

It does not edit the README's tables by hand. The README's status table and its precision line are generated, so
a changed figure that they show reaches the README through `tools/render.py`. A few figures in the README's prose
are written by hand (see [The generated regions](#the-generated-regions)); update those with the data file.
Otherwise the README changes only at a major milestone.

**An entry added after the Vol I report** goes on [errata/vol1-additions/](../errata/vol1-additions/README.md), with
its number, and in that folder's `changes.diff`. `tools/render.py --check` fails until `vol1_added` and
`vol1_added_transcription` (or `vol1_added_published`) in `data/audit.json` have the new count. These places state
the count by hand and are not checked: the additions page itself, the details by volume in
[STATUS.md](STATUS.md), [METHODOLOGY.md](../METHODOLOGY.md), [errata/README.md](../errata/README.md),
[errata/vol1.md](../errata/vol1.md), the README in `errata/vol1-corrected-source/`,
[scripts/README.md](../scripts/README.md) and `scripts/apply_report_to_source.py`, which stops if its own count is
not the page's.

Before committing, these must pass (the workflow in `.github/workflows/check.yml` runs all four on every push and
pull request):

```
python3 tools/render.py --selftest
python3 tools/render.py --check
python3 scripts/doc_hygiene.py --selftest
python3 scripts/doc_hygiene.py
```

## A major milestone

The README's hand-written text changes when a report goes upstream or is answered, when a volume's human check
starts or is completed, when a volume or digital text is added, or when the method changes in a way the README's
"How it works" describes.

## The generated regions

Each region is delimited by `<!-- generated:NAME:start -->` and `<!-- generated:NAME:end -->`:

| Page | Regions |
|---|---|
| `README.md` | `readme-status` (the status table), `readme-precision` (the all-volumes precision line) |
| `docs/STATUS.md` | `status-table` (status at a glance), `chart-lists` and `lists-table` (where each list stands) |
| `docs/HUMAN_REVIEW.md` | `chart-precision` and `precision-table` (the results) |

`tools/render.py --check` fails if any region, or any chart file, differs from what the data gives, so a count
edited by hand inside a region fails it, and so does a data file nobody re-rendered. It also fails if a counted
figure differs from what it counts in the errata files, or a sum does not add up; `tools/render.py` then writes
nothing. The text of each generated cell is in the data file, with each number written as `{name}`, the name of
a figure: a number written straight into that text is refused. A region missing, repeated or on another page,
an unknown or unused figure and a chart file the data does not draw stop the run (exit 2).

Text outside the regions is hand-written and not checked against the data. The details by volume in
[STATUS.md](STATUS.md), the prose of [HUMAN_REVIEW.md](HUMAN_REVIEW.md), [METHODOLOGY.md](../METHODOLOGY.md),
the README's prose and the errata lists still state some of these figures by hand: update them with the data
file. `tools/render.py` only reads the errata files; it never writes them.

## The charts

Two charts, each drawn twice in `docs/charts/` (`NAME-light.svg` and `NAME-dark.svg`) and shown through a
`<picture>` element, so that each of GitHub's themes gets its own: `lists` (where each list stands, on
[STATUS.md](STATUS.md)) and `precision` (the precision in the blind human sample, on
[HUMAN_REVIEW.md](HUMAN_REVIEW.md)). Every figure in a chart is also in the table beside it, and the alternative
text is generated from the same data. `tools/charts.py` draws them, with the palette of the companion Lean
repository's charts. Each colour has one meaning:

| Colour | Meaning |
|---|---|
| violet | sent upstream, after a person confirmed each row |
| green | confirmed by a person, not sent yet |
| orange | checked by a person one by one, not confirmed (held or removed) |
| blue | covered by the blind precision sample; and the precision estimate for those rows |
| gray | read by AI models, awaiting human check |
| pale gray | set aside by the pipeline, with a reason |
