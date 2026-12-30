# Human review

**The first human check is complete.** The
[entries added after the Vol I report](../errata/vol1-additions/README.md) are awaiting human check as entries; a few of
their places were in its sample.

One person answered all 224 active items on a private review page. The check was blind, with an exception for one mark
(below): the reviewer was never told which version was the digital edition and which the blind readers', and no machine
pick or score was shown. **For 15 of the 224 answers our program had shown the reviewer another place than the one in
question** ([the list](#items-shown-at-another-place)). Items were asked in one of two ways:

- **A/B question (95 answers).** The reviewer saw a crop of the page around the disputed line (the full page
  one click away), about 35 characters of context, and two versions of the span, A and B, in random order: one
  is the digital edition, the other the blind readers' version. The question was which version matches what is
  printed (A, B, both look the same, neither, or can't tell). On 58 of
  these answers the crop also showed a box, placed by our glyph matcher, meant for the disputed spot; on 4 of the 58 it
  was on another line. For one more answer the crop did not have the line.
- **Glyph picker (129 answers).** Where the two versions differ in a single character and the matcher had
  a place for the spot, the reviewer saw a printed line with that place boxed and tapped what is printed there,
  from 10 tiles of glyphs cut from PM's own pages ("none of these", "garbled" and "can't tell" were also
  possible). On 10 of the 129 the box was at another place. The matcher chose the tiles, but both versions could always
  be answered: each was among the tiles, or was the choice "No mark here". The tiles were in a
  fixed grouped order (marks, digits, Latin, Greek, other symbols), never ranked; 6 sample answers were given on
  an earlier version of the page, whose tiles were shuffled by item id. The tap was mapped to A, B or neither
  afterwards ([METHODOLOGY §4](../METHODOLOGY.md#4-adjudication)).

**An item-level note on 3 items.** Late in the check, a "[sic]" heads-up was added to 3 items (2 report-check
items and 1 sample item; two on p. 117, one on p. 110). It said that one of the two versions has odd-looking
characters that really are in its source text, checked by hand, without saying which version. It is not a
machine pick. It was added after the reviewer, answering the p. 110 item, noted that its
options looked like a LaTeX bug. Two of the three items had already been answered when the note was
added, so the reviewer can have seen it on at most one answer.

**One scored answer is not blind, nor is a second answer about the same mark.** On one sample item (✱50·72, p. 355)
the reviewer's blind answer was "neither". In a discussion afterwards, which was not blind, Claude suggested comparing
the mark with ✱50·74 and re-answering if it is a single bar, which is the proposed correction (so the suggestion
pointed toward the proposed reading), and said, wrongly (later retracted), that the Michigan copy independently showed
the same mark; it is the same scan ([METHODOLOGY §7](../METHODOLOGY.md#7-limitations)). The reviewer then described
the mark as a misprint (all they could make out was a dot, like a ghost image), and "garbled" was entered at the
reviewer's request. It replaced the blind answer and is the one scored. "Neither" and "garbled" both count against
precision, so the figures below are the same either way. The question about the same mark in the report check came
after the discussion; the answer was "neither", and the entry (draft entry 57) is held.

Detailed results are in the private source repository; this page gives the summary and, apart from ✱50·72 above and
the [items shown at another place](#items-shown-at-another-place), no per-item answers. The outcome of each Vol I
report-check entry is in [errata/vol1.md](../errata/vol1.md). The page had two checks:

1. **Vol I report check (113 items; 64 answered with the picker, 49 with A/B):** all 102 entries of the earlier Vol I
   draft and 11 draft additions, one by one. 90 entries were confirmed. 9 were shown at another place: of these, 6
   went into the report as if confirmed, 1 was removed and 2 were held. 3 more are held because the reviewer could not
   confirm them. The 11 additions were all confirmed ([Volume I](STATUS.md#volume-i-1910-print-gutenberg-78050),
   [errata/vol1.md](../errata/vol1.md)).
2. **Precision sample (111 items; 65 picker, 46 A/B):** a stratified sample of the pipeline's candidates and of
   rows the first judge rejected, which measures how many candidates a person agrees with.

**Withdrawn items.** 23 loaded items were withdrawn before scoring, each with a written reason:

- **14** Vol II items had been drawn from rows that the two artefact splits later set aside (7 page-marker
  placements, 4 LaTeX fragments, 3 notation representation). They were withdrawn before any answer was recorded
  and replaced by fresh draws from the 147 kept rows (seed 20261005).
- **6** were false items created by **our own text conversion**: LaTeX command names left as letters (for
  example "infty" where the source has ∞), so the two versions differed only because of our conversion, not
  in the source. The reviewer found them. A guard (`latex_leak.py`, with a regression test, in the private
  review tooling) now refuses to load such items.
- **2** were DP's own bracketed placeholders (for example [Del] for ∇). That is DP's convention for a sign that
  is converted later, not an error.
- **1** was DP's placeholder for ∂ written without brackets inside a subscript; the print's ∂ is encoded, so
  there is no print difference.

The 9 items withdrawn during the check were not replaced, and answers already given to 6 of them are not used.

## Items shown at another place

For each item our program cut a picture from the page: a crop, a boxed place, or both. All the pictures and crops of the
answered items were afterwards compared with the scan, line by line, in an AI-assisted reading. On 15 of the 224 the
reviewer was shown another place than the one in question, a neighbouring line in most cases: 9 in the report check and 6
in the sample. The answers to these 15 fit what was shown, or could have been given from it, and say nothing certain about
the place in question. On 2 more items the picker's box was misplaced too, but the answer was given on a crop with the
right line, and stands.

These 15 answers do not settle the places in question. For one of them, ✱30·12, the report check did (entry 31); for
the others no person's check at the right place is on record. In comments the reviewer called two more boxes misplaced,
on p. 197 (sample) and at ✱33·62, p. 268 (report check). By our reading both are on the right line, the first of them
just beside the disputed gap, so they are not in the list. The fifth column is what the scan has there by our
AI-assisted reading, not by a person's. By that reading each of the nine corrections of the report check agrees with the
print, so the six that were sent stay in the report. The other three were removed or held after the answers to these
pictures, and are awaiting human check at their own places
([errata/vol1.md §3](../errata/vol1.md#3-not-in-the-revised-or-final-report-6-entries)).

| Check | Place in question | What the picture showed | What was answered | The print, by our AI-assisted reading | What follows |
|---|---|---|---|---|---|
| report check | ✱1·4, p. 100, the statement | a crop of the paragraph below it, which says "q or p" in words | the correction | q ∨ p, as corrected | sent as entry 1; not confirmed at its place |
| report check | ✱25·37, p. 242, the dots after ⊢ | the dots of ✱25·39, two propositions below, boxed | the last dot of three, as in ✱25·39 and in the ebook | four dots, as in the correction | the entry was removed; the correction has not been sent |
| report check | ✱30·12, p. 248 | the E of ✱30·14, boxed; then a crop with ✱30·12 | the correction, on the crop | E!, as corrected | the answer stands (entry 31) |
| report check | ✱30·141, p. 248 | the E of ✱30·14, boxed | E, counted as the correction | E!, as corrected | sent as entry 34; not confirmed at its place |
| report check | ✱30·142, p. 248 | the E of ✱30·14, boxed | E, counted as the correction | E!, as corrected | sent as entry 35; not confirmed at its place |
| report check | ✱40·24, p. 324, the end of the statement | the p of p‘κ in line (1) of its *Dem.*, boxed | p, counted as neither | s‘κ, as corrected | the entry was held; the correction has not been sent |
| report check | ✱40·61, p. 327, the second R after ⊂ | the first R after ⊂, which is plain, boxed | plain R, counted as neither | R with a breve, as corrected | the entry was held; the correction has not been sent |
| report check | ✱84·13, p. 542, the statement | a crop with the line, but the box on the second line of its *Dem.* | the correction | Cls ex², as corrected | sent as entry 90; not confirmed at its place |
| report check | ✱84·133, p. 542 | a crop with the line, but the box on ✱84·132 | the correction | Cls ex², as corrected | sent as entry 94; not confirmed at its place |
| report check | ✱84·135, p. 542, the statement | the box on ✱84·134; the crop cuts ✱84·135 at its lower edge | the correction | Cls ex², as corrected | sent as entry 97; not confirmed at its place |
| sample, Vol I | ✱30·12, p. 248 | the E of ✱30·13, boxed | E, counted for the pipeline | E!, as the pipeline had it | left out of the score |
| sample, Vol I | ✱30·141, p. 248 | the E of ✱30·14, boxed | E, counted for the pipeline | E!, as the pipeline had it | left out of the score |
| sample, Vol I | p. 73, the last display with "will mean" | the first line of the page, boxed; the reviewer marked the box as misplaced and got a crop with the line | for the pipeline, on the crop | as the pipeline had it | the answer stands |
| sample, Vol II | ✱231·252, p. 735 | a crop with the line, but the box on ✱231·251 above it, which has the same words | for the pipeline | as the pipeline had it | left out of the score |
| sample, Vol II | ✱210·251, p. 621 | the ⊂ of ✱210·25 above it, boxed | ⊂, counted for the pipeline | ⊂, as the pipeline had it | left out of the score |
| sample, Vol II | p. 315, the line number (8) | the line number (7) two lines above, boxed | 7, counted as neither, against the pipeline | (8), as the pipeline had it | left out of the score |
| sample, Vol III | a line on p. 440 | the next line, boxed | for the pipeline | as the pipeline had it | left out of the score |

## Results

**Precision** is the share of scored pipeline-kept items where the reviewer picked the print reading the
pipeline proposed. "Neither" and "garbled" count against it; "both look the same" and "can't tell" are left
out (none occurred in this stratum). The 6 sample items shown at another place are left out too; the last column of the
table counts them, as they were answered. Each volume is reweighted across kinds of difference to the population it
covers, because the sample over-represents rare kinds. The 95% interval is Wilson's at the effective (Kish)
sample size. **This interval method was chosen when the answers were scored, not before.** The sample plan,
published before the check, promised to state the method, with its code, before any answers were scored;
that did not happen, and the method first appears in the private commit that scored the answers, after the
answers were in. The
**expected real differences** (expected to be real differences from the print, in our one scan) are the rows
the pipeline reports times precision, only for the population the sample covers; the raw candidate counts above
are unchanged.

<!-- generated:chart-precision:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/precision-dark.svg">
  <img alt="Dot plot of estimated candidate precision. The share of scored candidates for which the reviewer selected the proposed print reading is reweighted to the population each estimate covers. Each dot has a 95% interval. Items shown at another place are left out. One scored answer followed an unblinded discussion. Vol I 92% (76–98%) from 29 items scored, covering 268 rows; Vol II 96% (82–99%) from 29 items scored, covering 147 rows; Vol III 91% (71–98%) from 22 items scored, covering 159 rows; All three 93% (84–97%) from 80 items scored, covering 574 rows. The figures are also in the table below." src="charts/precision-light.svg" width="880">
</picture>
<!-- generated:chart-precision:end -->

<!-- generated:precision-table:start -->
| Volume | Population the sample covers | Items scored | Precision | 95% interval | Expected real differences | Counting the items shown at another place too |
|---|---|---|---|---|---|---|
| Vol I | The 215 body rows and 53 Introduction rows (268). Some of these rows are also report entries, among them ✱4·42, and were asked about one by one as well. | 29 | **92%** | 76–98% | about 247 of 268 (203–262) | 93% (78–98%) from 31 |
| Vol II | the 147 spans kept after both artefact splits; not the 2 follow-up spans kept after the draw or the 7 errata-page items | 29 | **96%** | 82–99% | about 142 of 147 (121–146) | 94% (80–98%) from 32 |
| Vol III | the 161 rows kept by the artefact review; 2 of them, of a kind with no scored item, are not covered | 22 | **91%** | 71–98% | about 144 of 159 (112–155) | 91% (72–98%) from 23 |
| All three | 574 rows | 80 | **93%** | 84–97% |  | 93% (85–97%) from 86 |

<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>
<!-- generated:precision-table:end -->

The chart and the table above are written by `tools/render.py` from [data/audit.json](../data/audit.json)
([MAINTAINING.md](MAINTAINING.md)).

**Judges' miss rate (rejected stratum).** In the rows where the first judge (Opus) picked the digital text, which are
not candidates (235, 281 and 595 rows in Vols I, II and III, after the set-aside filter and without repeats), the
reviewer sided with the print on 1 of 6, 1 of 7 and 1 of 7 scored items. Pooled, weighted by pool size: **15%
(5–38%)**. This is a miss rate for that stratum only, from 20 scored items, none of them shown at another place, not
an overall recall estimate. The three rows are not added to any list here yet.

**What the check does not cover.**

- Of the 15 answers given [at another place](#items-shown-at-another-place), all the targets except ✱30·12.
- One reviewer, and one scan per volume. The University of Michigan copy we tried as a second witness is the
  same scan as our page images, so where a mark is faint or broken, whether it is in the print or only in the
  scan is open ([METHODOLOGY §7](../METHODOLOGY.md#7-limitations)).
- The check measures the precision of the **differences** the pipeline reported. It does not look for errors
  that the digital text and our readings share, and our readings agreeing with Gutenberg may not be
  independent evidence: Gutenberg's credits say its text was produced from HathiTrust images, and which
  HathiTrust scan is not yet known ([METHODOLOGY §7](../METHODOLOGY.md#7-limitations)).
- Candidates in neither the sample nor the report check (most of the Vol I tier-2 rows, for example) are still
  awaiting human check.

## Sample design

- **Sample:** 120 items, 40 per volume, **stratified**. Each volume contributed 32 items from the **pipeline-kept**
  stratum (both judges picked the print; for the Vol I Introduction rows, Opus only, no veto; called "reported" in the
  data files, a pipeline label, not a report upstream) and 8 from the **rejected** stratum (Opus picked the digital
  text). Within the pipeline-kept stratum, items were allocated by kind of difference (insertion or omission,
  look-alike characters, numbers with stars and centred dots, dots, other): first 3 per kind (all rows if fewer), then
  the remaining places in proportion to the rows left, so rare kinds are over-sampled. The draw used a fixed seed
  (20261004); the Vol II replacement draw used seed 20261005. Redrawing it also needs the sampling frame (the
  candidate lists in file order), the kind rule and the allocation code. These are in the private source repository
  and will be published, except for Vol III rows, which contain DP text.
- **Vol III frame:** the sample was drawn from the 194 spans that passed both judges. After the artefact review,
  the estimate covers 159 of the 161 kept rows. The other 2 belong to a kind with no scored item. Of the 32
  pipeline-kept items, 6 were withdrawn and 3 are on set-aside rows and scored outside the estimate, which
  leaves 23. One of the 23 was shown at another place, which leaves 22 scored.
- **Top-up:** the plan allowed 32 more items for a volume with a borderline result, and promised to define
  "borderline", with the interval method, before any answers were scored. It was never defined, and no
  top-up items were drawn.
