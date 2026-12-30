# Status

The detailed status of the audit. Terms are defined in the
[glossary](GLOSSARY.md); the human check is described in [HUMAN_REVIEW.md](HUMAN_REVIEW.md).

The figures in the tables of the first two sections come from one file, [data/audit.json](../data/audit.json), which says
where each of them is from ([MAINTAINING.md](MAINTAINING.md)). The details by volume are written by hand.

## Status at a glance

<!-- generated:status-table:start -->
|  | Blind scan reading | Model judging | Published-errata filter | Human review | Reported upstream | Public list here |
|---|---|---|---|---|---|---|
| **Vol I** (Gutenberg #78050), body and drafted report | 🟡 2nd reading missing on 110 of 536 pages (109 of them carry 1,024 hunks); 5 pages not compared | 🟡 215 body rows pass both judges; of the 1,024 single-reading hunks, 155 have been judged by both models: 10 new candidates | 🟡 automatic matcher, with known gaps; PM's 50 published corrections to Vol I also compared with the ebook's source file by Claude: 42 in full, 6 in part, 2 not at all ([list](../errata/vol1-additions/README.md#the-published-errata-and-the-ebook)) | 🟡 the 102 report entries and 11 additions were asked about one by one, 9 of the 102 on a picture of [another place](HUMAN_REVIEW.md#items-shown-at-another-place): 90 entries confirmed; 6 sent without a check at their own place; 1 removed and 5 held, 3 of these after such a picture. The 11 additions were confirmed and merged into the final report (107 entries). The precision estimate for the body and Introduction comes from a sample: 92% (76–98%). Some of these rows are also report entries, among them ✱4·42, and were asked about one by one as well. Body and Introduction rows in neither check, and the 327 entries added later, are awaiting human check | 🟡 final report of 107 entries sent to Project Gutenberg's errata address. Project Gutenberg asked for and received a corrected source file. It has not yet applied the changes to the ebook ([correspondence](../errata/vol1.md#correspondence-with-project-gutenberg)). The 327 entries added later have not been sent | 🟡 all 102 report entries with their human-check status, the final report, the 11 confirmed additions, and the 327 entries added later; other candidates counts only |
| **Vol I Introduction** (pp. 1–88) | 🟡 2nd reader (Opus) on 44 of 88 pages | 🟡 Opus only (53 rows), no veto | 🟡 automatic matcher, with known gaps; the published corrections were compared here too, and one is only partly applied (p. 14, entry 108) | 🟡 in the Vol I sample (precision above); rows not checked one by one | ⬜ not reported | ⬜ count only, apart from entry 108 |
| **Vol II** (Gutenberg #78255) | ✅ all 816 pages, both readings | ✅ both judges done, including the 7 follow-up rows (2 kept, 5 set aside) | 🟡 17 rows classified by Claude; 5 errata apparently not applied, or only in part, awaiting confirmation | 🟡 sample checked: precision 96% (82–99%); rows not checked one by one | ⬜ not reported (156 candidates, 5 errata) | 🟡 full list; rows outside the sample awaiting human check |
| **Vol III** (DP, in progress) | ✅ all 512 images, both readings | 🟡 194 spans pass both judges; after the artefact review, 161 kept on 111 DP pages and 33 set aside with reasons | 🟡 checked against the Errata to Vol III (pp. ix–x) by Claude, not by a person: none of the rows is an already-printed erratum | 🟡 sample checked: precision 91% (71–98%); rows not checked one by one | ⬜ not yet; will go to DP through their process | — counts only (DP text unpublished) |

✅ done · 🟡 partial / in progress · ⬜ not started · — not applicable

<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>
<!-- generated:status-table:end -->

## Where each list stands

Each bar shows how far the checking of one list has gone. A person checked the violet and orange rows one by one. The
pink rows were sent too, but the picture shown to the reviewer was at [another
place](HUMAN_REVIEW.md#items-shown-at-another-place). For the blue rows a person checked a sample, whose result is the
[precision](HUMAN_REVIEW.md#results). The gray rows were read by AI models and are awaiting human check: most of them
are the [entries added after the report](../errata/vol1-additions/README.md). Three of them, in the first bar, were
left out of the report after such a picture. The pale rows were set aside by the pipeline; a few of them also received
a human answer.

Lists of one volume overlap and are not added together. The Vol I body row for ✱4·42, for one, is also entry 9 of the
final report, and many of the entries added after the report are also body rows or tier-2 rows. The sample
included a few of their places; as entries they are all awaiting human check.

<!-- generated:chart-lists:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/lists-dark.svg">
  <img alt="Bar chart: the audit status of rows in each list; lists of one volume overlap and are not added together. Vol I, draft report entries and draft additions, asked about one by one: 113 (101 sent upstream, after a person confirmed each; 6 sent upstream, but the reviewer was shown another place; 3 checked one by one, not confirmed (held or removed); 3 read by AI models, awaiting human check). Vol I, entries added after the report: 327 (327 read by AI models, awaiting human check). Vol I, body rows: 215 (215 covered by the precision sample). Vol I, Introduction rows: 53 (53 covered by the precision sample). Vol I, tier-2 rows and crop-check picks: 51 (3 sent upstream, after a person confirmed each; 48 read by AI models, awaiting human check). Vol II, candidates: 156 (147 covered by the precision sample; 9 read by AI models, awaiting human check). Vol II, published errata that appear not to have been applied, or only in part: 5 (5 read by AI models, awaiting human check). Vol II, set aside, besides 10 on the errata pages: 73 (73 set aside by the pipeline, with a reason). Vol III, candidates: 161 (159 covered by the precision sample; 2 read by AI models, awaiting human check). Vol III, set aside: 33 (33 set aside by the pipeline, with a reason). The counts are also in the table below." src="charts/lists-light.svg" width="880">
</picture>
<!-- generated:chart-lists:end -->

<!-- generated:lists-table:start -->
| Volume | List | Rows | Sent upstream | Sent, but shown at another place | Checked one by one, not confirmed | Covered by the precision sample | Read by AI, awaiting human check | Set aside |
|---|---|---|---|---|---|---|---|---|
| Vol I | draft report entries and draft additions, asked about one by one | 113 | 101 | 6 | 3 | — | 3 | — |
| Vol I | entries added after the report | 327 | — | — | — | — | 327 | — |
| Vol I | body rows | 215 | — | — | — | 215 | — | — |
| Vol I | Introduction rows | 53 | — | — | — | 53 | — | — |
| Vol I | tier-2 rows and crop-check picks | 51 | 3 | — | — | — | 48 | — |
| Vol II | candidates | 156 | — | — | — | 147 | 9 | — |
| Vol II | published errata that appear not to have been applied, or only in part | 5 | — | — | — | — | 5 | — |
| Vol II | set aside, besides 10 on the errata pages | 73 | — | — | — | — | — | 73 |
| Vol III | candidates | 161 | — | — | — | 159 | 2 | — |
| Vol III | set aside | 33 | — | — | — | — | — | 33 |

<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>
<!-- generated:lists-table:end -->

## Lean formalization

The companion Lean repository reports its own progress. What it proves and from which rules, how closely its
proofs follow PM's, and a comparison with other formalizations of PM are kept there, in one copy (links at commit
`63a1f8a`): [docs/PROGRESS.md](https://github.com/willmcginnis/principia-mathematica-lean/blob/63a1f8a/docs/PROGRESS.md), [docs/FIDELITY.md](https://github.com/willmcginnis/principia-mathematica-lean/blob/63a1f8a/docs/FIDELITY.md) and
[docs/FORMALIZATION_COMPARISON.md](https://github.com/willmcginnis/principia-mathematica-lean/blob/63a1f8a/docs/FORMALIZATION_COMPARISON.md). Its results are reported by the author. What it contributed to the text (✱1·4 and ✱4·42) is in
[errata/vol1.md](../errata/vol1.md) and in the README's [Lean formalization](../README.md#lean-formalization) section.

Apparent slips in the 1910 print itself, which the ebook follows, are noted in the Lean repository's
[docs/FIDELITY.md](https://github.com/willmcginnis/principia-mathematica-lean/blob/63a1f8a/docs/FIDELITY.md#what-the-proofs-found-in-the-text) (✱4·32 and ✱4·43, awaiting human check;
✱10·27, possibly a citation slip).

## Details by volume

Counts are pipeline outputs unless marked otherwise. A **candidate** is a row that passed the automated checks
described for its volume below. **The human check took each Vol I report entry one by one, 9 of the 102 on a picture of
[another place](HUMAN_REVIEW.md#items-shown-at-another-place). For
the other candidates it measured precision on a blind sample ([Human review](HUMAN_REVIEW.md)); rows outside the
sample are still awaiting human check.** The pipeline stages overlap, so the counts within a volume are **not**
added together. Terms are defined in the [glossary](GLOSSARY.md).

### Volume I: 1910 print, Gutenberg #78050

| | |
|---|---|
| Drafted report | **Will McGinnis sent the final report of 107 entries to Project Gutenberg's errata address. Project Gutenberg asked for and received a corrected source file. It has not yet applied the changes to the ebook.** The earlier draft had 102 entries: 80 in the draft report and 22 held back with weaker model support. One person was asked about each one, blind, with a picture from the scan ([Human review](HUMAN_REVIEW.md)). 96 went into the report: 76 of the 80, and 20 of the 22 held-back entries. The check confirmed 90 of them. For the other 6 (final report entries 1, 34, 35, 90, 94 and 97) our program had shown [another place](HUMAN_REVIEW.md#items-shown-at-another-place); our AI-assisted reading of the scan since then bears them out, and no person's check at their own places is on record. 1 entry was removed and 5 are held. Of these 6, three (✱25·37, ✱40·24 and ✱40·61) were left out after a picture of another place, and by the same reading the print has their corrections; the reviewer could not confirm the other three. [errata/vol1.md](../errata/vol1.md) lists every entry with its status and gives the final report in Gutenberg's preferred errata layout. 97 of the 102 come from the proposition pass and 5 from the proof replay ([METHODOLOGY §2](../METHODOLOGY.md#2-blind-reading)). The 11 draft additions (✱4·42 and the 10 new candidates below) were checked the same way, at their own places, and all were confirmed. They are merged into the final report, which has 107 entries: the 96 of the revised draft report and the 11 additions, in page order and renumbered ([errata/vol1.md §2](../errata/vol1.md#2-the-final-report-107-entries)). Will McGinnis sent the report; the messages exchanged with Project Gutenberg are listed by date in [errata/vol1.md](../errata/vol1.md#correspondence-with-project-gutenberg). |
| Full-page pass, body (pp. 89–666) | **215** substantive candidate rows on 163 identified propositions (27 rows not attributed to a proposition). Each has two blind Codex readings that agree against Gutenberg; both judges (Opus, then the Codex veto) picked the print. 50 of the 215 are on propositions already in the earlier lists (independent re-discovery). Both counts rest on proposition labels assigned by `body_final.py`, which takes the last proposition cited before the row, not always the one the row belongs to: ✱4·42 was filed under ✱2·11 that way and corrected by hand, other labels may be wrong too, and re-running the public `body_final.py` brings back the ✱2·11 label. Also 74 dot-only and 39 number-dot rows (low priority). **Coverage gap:** Reader 1 differed from Gutenberg on 536 comparable pages. Reader 2 was attempted on 433 of them and succeeded on 426. That leaves 110 pages without a second reading. 109 of them carry 1,024 Reader-1 hunks, which have one reading only (see the follow-up below); the 110th has only a hunk matched to a published erratum. 5 further pages had no Gutenberg page marker to split on, so they were not compared at all. |
| Body follow-up, single-reading pages | **8 new candidates, confirmed by the human check.** The 1,024 single-reading hunks on 109 pages went through the same triage as the body pass: 292 dropped as formatting, 654 set aside in blind-spot classes and 39 long alignment blocks dropped, so 985 were not queued. Both model judges ran on the other 39 (on 7 pages): 16 kept, 23 rejected. (A triage fix made later changes these counts to 651, 40 and 41. The 2 newly queued rows are page-marker placements, so the 8 candidates are unchanged; [METHODOLOGY §7](../METHODOLOGY.md#7-limitations).) Of the 16, 7 are already in the draft report and 1 is page-marker placement, not a text error. The other **8 are new candidates**, listed in [errata/vol1.md §5](../errata/vol1.md#5-new-candidates-from-the-body-follow-up-confirmed-by-the-human-check). 6 of them are "Cls ex² excl" in ✱84, where the ebook drops "ex". They had one blind reading plus two judges, which is weaker support than the 215 body rows. They were checked with the report entries and all confirmed; they are merged into the final report. ✱4·42 (below) is a body row, not one of these. A two-judge sample of 40 of the 654 blind-spot rows found nothing new ([METHODOLOGY §7](../METHODOLOGY.md#7-limitations)). **2 more new candidates, also confirmed by the human check.** Both judges then ran on the 76 other blind-spot rows of kinds the reader does write (breves, arrows and overlines; inverted commas, ! and ↓; restriction signs on pages where the reader writes them): 5 kept, 3 of them already in the earlier lists, and 2 new: ✱41·34 (p. 332) and ✱92·1 (p. 602), listed in §5 as N9–N10. In all, 155 of the 1,024 single-reading hunks have now had both judges and 869 have had no judge. |
| Full-page pass, Introduction (pp. 1–88) | **53** candidate rows. Checked less strictly than the body: Reader 1 (Codex) differed from Gutenberg and Opus picked the print in the forced choice; for one of them, on p. 73, a separate look at the place took the place of the forced choice. On 37 of them the second reader (Opus) agreed; on 16 there was no second reading. No Codex veto. |
| Further candidates | Proposition pass, tier 2: 47 rows where the crop check picked the print. Crop check of 83 blind-spot rows: 4 picks for the print (✱34·84, ✱35·01, ✱61·391, ✱80·41; the first and last are also held as uncertain). These 51 are outside the precision sample's population and outside the 102 draft entries. 3 of the 47 (✱84·241, ✱84·134 and ✱84·35) are also among the 11 additions, were confirmed as such, and are entries 88, 95 and 100 of the final report. The other 48 are awaiting human check. The Lean replay independently re-found ✱4·42 (p. 124), where the ebook omits the citation `⊢ . ✱3·26 .` that the print has on *Dem.* line (2). This is not an additional candidate: it is already one of the 215 body rows above (it was first filed there under ✱2·11 by the labelling rule described above; the label was corrected by hand), so it is not counted again here. It was not in the earlier draft report; it is entry 9 of the final report. It is listed in [errata/vol1.md §4](../errata/vol1.md#4-found-by-the-lean-replay-confirmed-by-the-human-check); the human check confirmed it. |
| Added after the report | **327 entries, awaiting human check, not sent** ([errata/vol1-additions/](../errata/vol1-additions/README.md)). **The list is not complete:** only part of Volume I has been read in full beside the ebook's source; elsewhere the full-page pass had gaps, and Claude compared selected passages with the source, so more differences are to be expected ([how much was read](../errata/vol1-additions/README.md#how-much-of-volume-i-was-read)). 8 entries are for the authors' own published corrections to Volume I that the ebook lacks or has only in part (pp. 14, 253, 329, 453, 522, 574 and 614). 319 are transcription differences: 10 found beside those corrections (pp. 253 and 329) and 309 others, from p. 141 to p. 663. Of the 309, 116 are also among the 215 body rows above, and 34 are also among the 47 tier-2 rows, two of them on one row. One more published correction, for ✱14·111 (p. 184), is not in the ebook either and is left out there, with the reason. The corrected source file in this repository is the one Project Gutenberg received and has the 107 entries of the report only. <details><summary>The 309 others by chapter, and how they were found</summary>150 in ✱22 to ✱94, during the work on the companion Lean formalization: entries 126 to 148 in ✱22 to ✱94; 149 to 170 in ✱50 to ✱52, pp. 349 to 366; 173 to 193 in ✱53 and ✱54, pp. 369 to 382; 201 to 219 in ✱55, pp. 383 to 394; 223 and 225 to 231 in ✱56, ✱60 and ✱61, pp. 399 to 413; 232 to 258 after ✱24·52, p. 239, and in ✱62 to ✱65 and ✱70, pp. 414 to 442; 259 to 274 at ✱24·51, p. 239, and in ✱70 to ✱73, pp. 443 to 477; and 275 to 288 in ✱73, ✱74 and ✱80, pp. 482 to 518.<br>39 in the Summary of ✱30 and in ✱32 to ✱38 (entries 289 to 327, pp. 247 to 313), all at places that earlier comparisons of the ebook with the print had found, 29 of them named again in a reading of the demonstrations of ✱30 to ✱71 for lines that are false.<br>106 in ✱9 to ✱24, ✱81 to ✱88 and ✱90 to ✱97 (entries 329 to 434, pp. 141 to 663), all but three at places that the earlier comparisons had found, 87 of them named in readings of the demonstrations there for lines that are false.<br>14 more: 7 on p. 197, 3 on p. 198, one at ✱22·59 (p. 222), one at ✱35·89 (p. 289), one at ✱40·02 (p. 320) and one at ✱60·01 in the Summary of ✱60 (p. 406).</details> |
| Held as uncertain | Two separate sets, 11 rows in all, none of them in the drafted report. 7 tier-2 items, whose answers were re-read as BOTH after a parsing fix; these are not counted in the 47 above. And 4 crop-check rows whose verdict changes with the effort setting, on 3 propositions: ✱34·84, ✱80·41 (twice, pp. 505 and 510) and ✱90·31. |

### Volume II: 1912 print, Gutenberg #78255

| | |
|---|---|
| Candidates | **156 candidates, not checked one by one**: a blind sample of 32 of the 147 kept spans, 3 of them shown at [another place](HUMAN_REVIEW.md#items-shown-at-another-place) and left out, gave a precision of 96% (82–99%) ([Human review](HUMAN_REVIEW.md)); the other rows are awaiting human check. 149 spans on 125 printed pages where both judges (Claude Opus and Codex) pick the print over Gutenberg's text, plus 7 further candidate discrepancies among the 17 judged rows on pages that carry a published erratum. Those 17 were classified one at a time against the erratum text by Claude, not by a person. One of the 7 (S3) lies inside a definition that an unapplied erratum replaces, so it is probably superseded. All 816 pages have both blind readings; the Opus forced choice ran on 997 rows. |
| Set aside | 73 judged rows, besides 10 of the 17 on pages with a published erratum. 68 classified as comparison artefacts, not text differences: 51 page-marker placements, 10 LaTeX fragments left by a rendering bug (now fixed), 1 small-capital typography, and 6 notation-representation rows (4 with the same glyph written two ways, 2 where the readers wrote a mark wrongly). Inside three of the page-marker rows there is a real difference that the rule passed over ([errata/vol2.md §6](../errata/vol2.md#6-differences-inside-set-aside-rows)). Listed in [errata/vol2.md](../errata/vol2.md#4-set-aside-classified-as-comparison-artefacts-68-rows). And 5 follow-up rows that the judges did not both pick as the print ([errata/vol2.md §5](../errata/vol2.md#5-set-aside-follow-up-rows-rejected-by-the-judges-5-rows)). |
| Published errata | **5 published errata that appear not to have been applied, or only in part** (pp. 11, 71, 82, 334, 606). The transcriber's note says the published errata were applied; three appear to have been missed, one made at another line (p. 334) and one made in part (p. 606). Four are in the "Additional errata" printed in Vol III, so they are easy to overlook. Awaiting human confirmation. |
| Follow-up | Re-comparing the 17 pages affected by the renderer fix found 6 reader-agreed hunks (on 6 of those pages), and a set-aside row on p. 497 hid Gutenberg's `*183-26`. Both judges ran on these 7: 2 kept (pp. 191, 225; included in the 149 spans above), 5 set aside ([METHODOLOGY §4](../METHODOLOGY.md#4-adjudication)). |
| Reporting | Not yet reported. See [errata/vol2.md](../errata/vol2.md). |

### Volume III: 1913 print, Distributed Proofreaders project in progress

For Volume III, this repository gives counts, methods and page numbers. DP's text is unpublished and is neither
quoted nor redistributed here ([METHODOLOGY §1](../METHODOLOGY.md#1-sources)).

| | |
|---|---|
| Candidates | All 512 images of the 1913 print have both blind readings. **161 candidates on 111 DP pages**, not checked one by one: a blind sample gave an estimated precision of 91% (71–98%) for 159 of the 161 candidates (one item, shown at [another place](HUMAN_REVIEW.md#items-shown-at-another-place), is left out) ([Human review](HUMAN_REVIEW.md)); the other rows are awaiting human check. They are what remains of 194 spans on 128 DP pages where Opus and Codex both pick the 1913 print over DP's text (table-of-contents leader dots excluded, because DP's guidelines omit them), after an artefact review like the one for Vol II ([METHODOLOGY §4](../METHODOLOGY.md#4-adjudication)). Earlier sub-count, pages 1–249: the Opus forced choice ran on 139 rows and picked DP's reading on 79, the print on 50 and neither on 8 (plus 1 "both" and 1 malformed answer); the Codex veto kept 31 of the 50. |
| Set aside | 33 of the 194, each with a written reason: 14 notation representation (the same printed sign written two ways), 12 residue of DP's in-round markup that our comparison failed to clean, 4 in set-aside classes, and 3 that a re-run of the current comparison does not reproduce. They are classed as comparison artefacts or as rows in set-aside classes (marks the readers cannot be trusted on), and are not counted as candidates. |
| Published errata | The Errata to Vol III printed in the volume (pp. ix–x) were transcribed from the scan by Claude; no person has checked the transcript, which marks 3 readings as uncertain. They were then checked, again by Claude, not by a person: the 14 judged rows (10 distinct differences) on the 7 erratum pages that have judged rows were classified, one distinct difference at a time, and none of the rows is an already-printed erratum. |
| Sample items on set-aside rows | 9 of the 32 sampled Vol III pipeline-kept items turned out to be on rows the artefact review set aside. 6 of them were withdrawn before scoring (our conversion artefacts and DP placeholders, see [Human review](HUMAN_REVIEW.md)); the other 3 were answered and scored, but are kept out of the Vol III estimate. |
| Reporting | Will be reported to DP through their process, while the formatting round is open, so corrections land before the book is posted. |
