# Glossary

- **Scan image / printed page / DP page.** A *scan image* is one page image of the printed book (a DjVu page for
  Vols I–II, an image in the UMich sequence for Vol III). A *printed page* is the page number printed in the book.
  A *DP page* is one page file of Distributed Proofreaders' Vol III project. The offsets between them are in
  [METHODOLOGY §1](../METHODOLOGY.md#1-sources).
- **Blind reading.** A model transcribes a page image without being shown the digital text.
- **Proposition pass.** The first check of Vol I, pp. 98 to 666: blind readings of each page compared with Gutenberg
  one proposition (formula) at a time. 97 of the 102 entries of the Vol I report's draft come from it ([METHODOLOGY
  §2](../METHODOLOGY.md#2-blind-reading)).
- **Full-page pass.** The later check of whole pages (prose, formulas, footnotes): blind readings compared with the
  digital text of that page. In Vols II and III every page has two. In Vol I some pages have only one, and five
  pages were not compared ([METHODOLOGY §2](../METHODOLOGY.md#2-blind-reading)).
- **Hunk / span / row.** The comparison yields *hunks*: places where a reading and the digital text differ. A
  *span* is the disputed text of one hunk. A *row* is one hunk as it moves through the pipeline (one line in a
  data file or table). Several rows can fall in one proposition, and one proposition can carry several rows.
- **Set-aside class.** A kind of difference that the readers get wrong so often that it is taken out, before the
  judging or after it, and not counted as a candidate (e.g. the inverted D, arrows over letters, and in Vols II and
  III PM's dots). Which classes were taken out, and when, differs by pass. Set aside does not mean unimportant
  ([METHODOLOGY §3](../METHODOLOGY.md#3-comparison)).
- **Forced choice.** The judging step: a model is shown the page image and two unlabelled versions of one span
  (A and B, in random order; one is the digital text, the other the blind reading) and must say which one is
  printed: A, B, BOTH or NEITHER.
- **Veto.** A second, independent forced choice by a model from a different family (Codex). A row is kept only
  if both judges pick the print; the veto can only remove rows, never add them.
- **Crop check.** For selected rows (197 in the Vol I proposition pass: 114 tier-2 and 83 blind-spot rows): the band
  of the page with the whole proposition is cut out of the full-resolution scan, as two overlapping halves one above
  the other, and judged mark by mark by Opus.
- **Tier 2.** In the Vol I proposition pass, the 114 rows decided by the crop check. In most of them fewer than four
  readings agreed against Gutenberg, or the row was left unresolved ([METHODOLOGY §2](../METHODOLOGY.md#2-blind-reading)).
- **Candidate.** A row that passed the pipeline's automatic checks. Not confirmed by a person unless its status
  says so.
- **Awaiting human review / awaiting human check.** No person has checked this row against the scan. After the
  human check, this applies to every row except the Vol I report entries, the 11 Vol I additions and the
  sampled items; for the sampled populations a measured precision is given instead. It does apply to the
  places in question of the 15 items [shown at another place](HUMAN_REVIEW.md#items-shown-at-another-place), except
  ✱30·12, confirmed as report entry 31.
- **Deep embedding** (Lean section). PM's formulas are represented as a data type inside Lean, and every PM
  proposition counted is derived only from PM's own primitive propositions (the system also has an opt-in
  comprehension rule that no counted proposition uses; footnote 6 of the Lean repository's
  [formalization comparison](https://github.com/willmcginnis/principia-mathematica-lean/blob/63a1f8a/docs/FORMALIZATION_COMPARISON.md)). Lean's logic is not used to prove PM's theorems directly.
