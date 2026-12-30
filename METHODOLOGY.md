# Methodology

Everything here is provisional and will change as the review continues.

Model output is treated as evidence, not as truth.

Parameters below are those used for the runs reported here. Numbers are labelled **MEASURED** (we ran it) or
**DOCUMENTED** (taken from someone's documentation and not independently checked). Unless a section says otherwise,
every count is a pipeline output. The human check took each Vol I report entry one by one and measured precision on a
sample, blind except for one mark (✱50·72); for 15 of its 224 answers our program had shown the reviewer another place
than the one in question ([docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md#items-shown-at-another-place)). Rows in neither
the report check nor the sample are awaiting human check (§7). "Checked by Claude" below means checked by the
orchestrating model, not by a person. Terms are defined in the [glossary](docs/GLOSSARY.md).

## 1. Sources

| Volume | Digital text under audit | Page images | Page alignment |
|---|---|---|---|
| I | Project Gutenberg #78050 (HTML, LaTeX in `data-tex`) | Commons `Russell, Whitehead - Principia Mathematica, vol. I, 1910.djvu`, 696 pp., 2720 × 4585 at native resolution | DjVu page = printed page + 22 (MEASURED) |
| II | Project Gutenberg #78255 | Commons Vol. II 1912 DjVu, 816 pp., rendered 2720 px wide and 4,324–4,442 px tall (MEASURED on 21 sampled pages), SHA-1 `09eb65c3…` verified | DjVu page = printed page + 40 (MEASURED on 18 sampled pages, all agree) |
| III | Distributed Proofreaders (DP) project, formatting round, not yet posted (third proofing round complete on all 501 pages) | UMich Historical Mathematics Collection `aat3201.0003.001`, 1913 first edition, 512 images, IIIF, resampled to 2720 px wide | image = DP page + 6 (e.g. DP page 12 is image 18; MEASURED by text similarity on all 496 matchable pages) |

Most of Archive.org's Vol III copies are of the **1927 second edition**, which reproduced the pages of 1913
photographically (Bernard Linsky, *The Evolution of* Principia Mathematica, Cambridge University Press, 2011, §2.8).
They are not used, since the Vol III scan above is of the 1913 volume itself. One, `cu31924001575244` (Cornell), is a
first edition of 1913, from another physical copy than our scan, and `B-001-004-307` is such a copy of Vol II (1912).
Neither has been used as a second witness yet. We found no such copy of Vol I there.

Image resolution differs by volume and stage:

- **Vol I, reading and judging:** 1920 px wide JPEGs (`djvuN.jpg`, e.g. 1920 × 3236). These are Commons' own
  renders of the DjVu, downloaded with [`scripts/fetch_vol1_pages.sh`](scripts/fetch_vol1_pages.sh) (Commons caps
  page thumbnails at 1920 px). The blind readers and both judges saw these images, in both the proposition pass
  and the full-page pass.
- **Vol I, crop check:** the page is rendered from the DjVu at native resolution (2720 px wide) with `ddjvu`
  ([`scripts/bs_check.py`](scripts/bs_check.py)), and a band with the whole proposition is cut out of it.
- **Vol II:** every page is rendered from the DjVu at native resolution
  ([`scripts/render_djvu.sh`](scripts/render_djvu.sh)); readers and judges saw the same 2720 px image.
- **Vol III:** IIIF images resampled to 2720 px wide.

DP's Volume III text is unpublished work in progress. It is not redistributed here, and no part of it is
quoted. For Volume III this repository gives only counts, method and page numbers; findings go to the DP
project team through DP's own process.

## 2. Blind reading

### Full-page pass (Vol I Introduction and body, Vols II and III)

Each page image is transcribed in full (prose, formulas, footnotes) by two runs that are never shown the
digital text:

- **Reader 1:** OpenAI Codex at the server's default reasoning effort. When effort is left unset the client sends nothing. On our §5 benchmark it performed similarly to `low`/`medium`; what the server does with an unset effort is not established.
- **Reader 2:** for the Vol I body and Vols II–III, the same Codex model at `high` effort. It is a deliberately
  different second witness, not a better one. For the **Vol I Introduction** (pp. 1–88), Reader 2 was
  **Claude Opus**. Claude's output filter blocked many of its full-page transcriptions, so Opus produced a
  reading for only 44 of the 88 pages. That is why Opus was later dropped as a reader of the full-page pass. In that
  pass it has since been used only for one-line judgements (§4).

Coverage (MEASURED from the comparison record): Vols II and III have both readings on every page. In the Vol I
body (pp. 89–666), Reader 1's reading differed from Gutenberg on 536 compared pages. On 5 further pages
(pp. 90, 93, 344, 374, 487) Reader 1 produced a reading, but the Gutenberg text could not be split out at a
page marker, so they were not compared. Of the 536 compared pages,
Reader 2 was attempted on 433 and succeeded on 426 (7 failed). The other 103 were never attempted; the rule
that chose the attempted pages was not recorded. That leaves 110 compared pages with no second reading.
109 of them carry the 1,024 Reader-1 hunks that have only one reading (their follow-up is in §7). The 110th has only one hunk, and it
matched a published erratum.

The prompt ([`scripts/prompt_full.txt`](scripts/prompt_full.txt)) asks for a faithful transcription and says to ignore
handwriting. The Commons Vol I copy carries a reader's handwritten corrections that match PM's
own published errata. Each run gets an empty working directory and only the page image.

### Proposition pass (Vol I, earlier)

Of the 102 entries of the earlier Vol I draft ([`errata/vol1.md`](errata/vol1.md)), 97 come from this earlier,
proposition-level check; the other five come from the proof replay below. (The final report also has 11 from the
full-page pass.) The check was run in three batches on the same 1920 px page images. Readers were given only the page
image, never the digital text. They were not sandboxed, though, so this rests on the prompts and the working
directory; no log shows a reader opening the ebook.

- **Batch 1 (pp. 98–131).** One Claude reader read each page (the model was not recorded; the script's default
  was Claude Sonnet). For each disputed proposition, Claude Opus re-read it from the page, shown neither
  reading. A pilot Codex reading of two of these pages agrees with the print reading.
- **Batch 2 (pp. 132–250).** Claude Opus read each page. For each disputed proposition, Opus re-read it from the page,
  shown neither reading. Claude Sonnet was then shown the page and the two versions (the blind reading and
  Gutenberg's) unlabelled, in random order, and picked one, or neither (2 of its 34 answers); so this judge did see
  Gutenberg's version, as one of the two options. Codex read the page independently. Its logs record "reasoning
  effort: none". We have not checked whether that is how the client reports an unset effort (compare §5).
- **Batch 3 (pp. 251–666, ✱31–✱97).** As batch 2, except that Codex read the disputed pages after the first Opus
  reading and before the re-reading, and its reading was used as a filter: a row where it agreed with Gutenberg was
  dropped. A row went on where it agreed with Opus (112 rows) and also where all three readings differed (100 rows).
  The same Codex reading was then counted as the fourth witness, so it is not an extra check. **Tier 1** is 65 rows
  recorded as all four agreeing against Gutenberg (52 were entries 29–80 of the earlier 80-entry draft report, and 13
  were held back). 74 places have that record; 7 of the other 9 went to tier 2, 2 were taken up in neither (both on p.
  540), and the rule that chose the 65 was not recorded. **Tier 2** is the 114 rows sent to the crop check (§4.3),
  which picked the print on 47: 61 where three of the four agreed against Gutenberg, 22 where only the first reading
  and its re-reading did, 24 left unresolved, and the 7 just named. Rows that differ only in dots over relation signs
  or in the restriction signs (83 rows) went straight to the crop check, which picked the print on 4.
- **Proof replay.** Replaying the ✱1–✱5 proofs by machine found 5 further places. Four are proof lines (in ✱2·16, twice in
  ✱2·36, and in ✱3·3), each checked by one Opus reading of the line from the page. The fifth, the star missing from the
  number ✱1·5, had no such reading.

None of the 102 draft entries went through the crop check. Three of the 11 entries added to the final report did, as
tier-2 rows (entries 88, 95 and 100). 49 of the 102 entries in the earlier draft were also found independently by the
later full-page pass, with both judges picking the print. The introductions of the two earlier drafts said which
entries were checked which way by machine (the first one's text is in
[`scripts/pg_errata_render.py`](scripts/pg_errata_render.py)); the final report's gives the way of the human check
only, in totals. §5b explains why 22 entries were held back.

## 3. Comparison

Both sides are reduced to one normalized character stream per page:

1. LaTeX is mapped to Unicode with a shared symbol table: `\supset` → ⊃, Greek names → letters, `\text{…}` kept as words, array and alignment markup removed. For Vols II and III, [`scripts/normalize.py`](scripts/normalize.py) replaces recognized backslash-prefixed macro names. Inside math segments it also replaces bare alphabetic names of five or more letters from its `MAC` table, even within a word. Its separate pass there for bare Greek names matches names of four or more letters with no adjacent lowercase ASCII letter. Some substitutions apply throughout the text, including removal of `quad` from words such as `quadratic`. An earlier version of the script also replaced macro names inside ordinary words (for example, "capital" became "∩ital"). After that was corrected, the Vol II and Vol III comparisons were rerun. Rows already judged kept their verdicts; only rows not judged before went to adjudication (§4).
2. For Vol III, DP's in-round markup conventions (bracketed arrow and breve notation, small-capital tags and the like) are mapped to the same forms.
3. All whitespace is removed, so spacing never creates a difference. Word splits and joins are checked separately on a word stream.
4. Footnotes are re-attached to their page, and running heads and page numbers are dropped.

`difflib` then yields hunks (replace, insert, delete). [`scripts/fullpage_compare.py`](scripts/fullpage_compare.py)
labels each hunk by what Reader 2 did at the same place:

| Label in the script | Meaning |
|---|---|
| `agree` | Reader 2 made the same change. Where both readers read the page, only these go forward (3 others were judged on the Introduction, and none was kept). |
| `opus_other` | Reader 2 made a different change at that place. |
| `opus_matches_pg` | Reader 2 agrees with the digital text. |
| `no_opus` | No Reader 2 text for that page. These were judged too on the Introduction (16 of its 53 rows are of this kind), and on the body in a follow-up (§7). |
| `applied_erratum` | The matcher found the hunk's two readings inside a published erratum for that page. It does not look at the proposition or the line, so the erratum it names can be another one (§4.4). |

The `opus_*` names date from the Introduction run, where Reader 2 was Opus. The script reads Reader 2 from the
directory named by `SECOND` (default `opus`, which reproduces the Introduction run). The body and Vol II runs
set `SECOND=codexhi`, so for them the labels mean Codex at high effort.

Gutenberg's text is split into pages at its `[Pg N]` markers. Where a marker sits a line early or late, whole
lines show up as "missing" on one page and "extra" on the next. Vol II rows of this kind are now set aside by
rule (§4.5). A rendering bug also left LaTeX fragments in the Gutenberg stream wherever a formula contained `<`.
It is fixed in `fullpage_compare.py`, and the Vol II rows it produced are set aside (§4.5). The Vol I TeX-residue class
(2 rows, discarded) has another cause: `beginsplit` and `endsplit` on p. 170, from a LaTeX environment that the renderer
does not remove.

**What the comparison cannot see.** Some real differences are gone before the two streams are compared:

- *Curly brackets.* Both comparisons delete them, because the readers often left them out (the parser for
  propositional formulas, `dots.py`, reads them as round brackets). The ebook's formulas
  often have grouping brackets that do not show where the print has curly brackets, and no row could come of it. Many of
  the entries added after the report are such places, found in other ways.
- *PM's accent and the inverted comma.* x′ and x‘ are one character after normalization. Entries 189 to 193, 281 and 282
  of [the additions](errata/vol1-additions/README.md) are of this kind.
- *The rest of a formula after a wide space.* The proposition comparison cuts a formula at `\quad` or `\qquad`, meant for
  the reference at its end. Where the space stands inside the formula, everything after it was left out of the comparison.
- *Accents and arrows over letters, and dots over signs,* in the normalizer used for Vols II and III (`post()`):
  breve, circumflex, overline, single dots and one-headed arrows are removed from both sides. The two-headed arrow is not.

### Set-aside classes

Some differences are systematic reader blind spots, not evidence. The classes, and the stage at which they were taken out,
differ by pass:

- In Vols II and III, the pairs listed below were to be set aside before the judging. Some pairs were judged all the
  same: the two IV/iv rows of Vol II (pp. 191 and 753), and on Vol III some on pp. 1–249 (§8, item 2) and the four that
  the artefact review then took out (§4.6).
- In the Vol I body pass, `body_triage.py` set aside, before the judging, the inverted D, arrows, breves, overlines and
  dots over letters, and pairs of restriction signs, bars, arrows, inverted commas, ! and ℩. Rows that differ in a dot or
  between ∃! and E! were judged. Of those the judges kept, 74 dot-only and 39 number-dot rows were then put in a class of
  their own (low priority), and nine rows that differ in ∃ or E are among the 215.
- Of the rows set aside in the Vol I body, 40 and 76 were judged later (§7).

The pairs:

- PM's dot punctuation when only dots, colons or commas differ;
- the inverted D (ᗡ) read as C, Cl or D;
- E! vs ∃!;
- arrows and breves over letters;
- dotted operators (⊂̇, ∩̇);
- capital vs. small subscripts, which Unicode cannot express (P/p, S/s, C/c);
- ℩ vs 1;
- case-only differences in small-capital roman numerals (IV/iv);
- and, for Vol III, bracket residue from DP's in-round notation.

These classes are listed in [`scripts/normalize.py`](scripts/normalize.py) (`SETASIDE`, `PAIRS`, `blind()`) and,
for the Vol I body pass, [`scripts/body_triage.py`](scripts/body_triage.py). Some entries of the Vol I report
fall in these classes. Those of the 102 draft entries were not taken from the full-page pass, and the introduction of the
revised draft said what machine check each one had had (§5b).

## 4. Adjudication

1. **Forced choice (Claude Opus 5.5, effort `high`).** The judge sees the full page image and two unlabelled readings, A and B, of one short span (about 35 characters either side), in random order. It is asked to answer with one line: A, B, BOTH or NEITHER, plus at most 15 words naming the printed difference, not to transcribe, and to judge only the print, not mathematical correctness. The script does not check the form of the answer: 27 of the 144 answers for the Introduction and 172 of the 1,002 for the body are longer than 15 words.
2. **Veto (OpenAI Codex, effort `high`).** The same forced choice, run independently on rows Opus decided for the scan. A row is kept only if both judges pick the scan reading. In the Vol I body, Opus picked the scan on 495 rows. 29 of these were long whole-line rows (page-alignment shifts) and were removed before the veto. On the other 466, Codex picked the scan on 339, Gutenberg on 6, neither on 120 and both on 1. That sample was preselected for Opus scan wins, so the split does not measure Codex's own bias. Codex is the readers' model family, so its acceptance is never treated as confirmation on its own. It is used only to remove rows. **The 53 Vol I Introduction rows had no veto** (§6 and [docs/STATUS.md](docs/STATUS.md)).
3. **High-resolution crop check (the 114 tier-2 rows and 83 blind-spot rows of the proposition pass, §2).** The proposition is located, the band is cropped from the native-resolution DjVu (left and right halves stacked), and Opus gives a mark-by-mark verdict. On the tier-2 rows it picked the print on 47. The first count was 54, because the script that reads the answers had taken `BOTH` for `B` on 18 rows; on 7 of them `B` was the print, and on 11 it was Gutenberg's text. After that was corrected, the 18 saved answers were read again, with no new model calls, and the 7 rows are held as uncertain.
4. **Published-errata filter.** PM printed its own errata. A hunk that matches a published correction is taken for the digital edition correctly applying the author's errata, and it is not reported as an error. The automatic matcher compares the readings with the errata of the same page only, not of the same proposition or line. On Vol I it matched 50 hunks, and in at least four of them it named the wrong erratum (p. 242, ✱25·412, and p. 453, lines 3, 6 and 7 of the demonstration of ✱71·25); at those four the ebook does have a published correction, another one of the same list. The lists used:
   - **Vol I:** Vol I's own errata slip (1910), the "Additional Errata to Volume I" printed in Vol II, and the "Additional Erratum to Volume I" printed in Vol III (p. x). Two faults in how the program read these lists: the last one, a single correction to p. 574, was not read, because the program looks for the word "page" and the list has "p."; and three corrections to Volume II, which stand on the same page of Vol II, were read as if for Volume I. No Vol I hunk was filtered out by one of those three. The filter looks only at places where a model's reading of the scan differs from the ebook. Where both have the uncorrected 1910 reading there is no hunk, so an erratum the ebook has not applied does not show up. For that, Claude compared the three lists with 78050-src.htm directly and read the pages concerned; the result is in [errata/vol1-additions/](errata/vol1-additions/README.md#the-published-errata-and-the-ebook), awaiting human check.
   - **Vol II:** Vol II's own errata list and the "Additional errata to Volume II" printed in Vol III. For Vol II, the 17 judged rows on pages that carry a published erratum were held out and classified one at a time against the erratum text and the page image, by Claude (not a person). Claude classified 8 as Gutenberg applying an erratum (two of them, pp. 334 and 606, turned out to be applied at another line, or in part: [errata/vol2.md §1](errata/vol2.md#1-published-errata-that-gutenberg-appears-not-to-have-applied-or-only-in-part-awaiting-human-review)), 7 as further candidate discrepancies the erratum does not touch, 1 as page-marker placement and 1 as small-capital typography. One of the 7 (S3) lies inside the p. 71 definition that an unapplied erratum replaces, so applying the erratum would probably supersede it.
   - **Vol III:** the Errata to Volume III printed in Vol III (pp. ix–x), transcribed from the scan by Claude; no person has checked the transcript, which marks 3 readings as uncertain. As for Vol II, the automatic matcher is not used: the 14 judged rows (10 distinct differences; 7 rows on DP page 187, printed page 177, repeat 3 of them) on the 7 erratum pages that have judged rows were classified, one distinct difference at a time, against the erratum text and the page image, by Claude (not a person). None of the rows is an already-printed erratum, so this filter sets aside no rows.

   The automatic matcher has known gaps: it can both miss and over-match (§8).
5. **Vol II artefact split.** After both judges, [`scripts/vol2_split_artefacts.py`](scripts/vol2_split_artefacts.py) sets aside, with a written reason per row:
   - rows that disappear when the page is re-compared after the rendering bug described in §3 was fixed (10);
   - small-capital roman numerals (1);
   - notation representation (6): in four, the same printed glyph written two ways: Gutenberg's ⇷ (normalized to ↦) vs the readers' ←∔ (normalized to ←+), and a double inverted comma that our normalizer had split (into `''`, by moving a breve in between) vs the readers' “ (normalized to `"`). In the other two the readers wrote a mark wrongly and Gutenberg agrees with the print: a diaeresis for the dot and comma below an arrow (p. 429), and a diaeresis for the single dot over s (p. 458). The rule is `notation()` in [`scripts/normalize.py`](scripts/normalize.py). It is not yet part of `blind()`, so it has not been applied to the Vol I counts; the Vol III artefact review applies it (§4.6);
   - page-marker placement (51). This covers whole text on one side only, at the very start or end of a page, that is found again (similarity ≥ 0.85) at the end of the previous page's reading or the start of the next page's Gutenberg text. 48 rows meet the rule; the other 3 were decided by Claude looking at the page images. A similarity of 0.85 lets a small difference inside the moved text pass, and marks that the normalizer removes (§3) are not compared at all: three differences are named in [errata/vol2.md §6](errata/vol2.md#6-differences-inside-set-aside-rows).

   Re-comparing the 17 affected pages with the fixed renderer also found 6 reader-agreed hunks, on 6 of those pages, that had never been judged, and the set-aside p. 497 row hid a possible `*183-26` slip. Both models judged these 7 follow-up rows, and each row records both picks, the A/B order and the date. Both judges picked the print on 2 (p. 191: Gutenberg ⊢, print ⊣; p. 225: Gutenberg ✱, print ·), which are kept. The other 5 are set aside as rejected by the judges, each with a reason: two printer's signature marks (pp. 179, 227), a paragraph plus signature mark that Gutenberg places at the top of the next page (p. 275), and two where only Opus picked the print (p. 558 `<br>`, p. 497 `*183-26`).

   Of 222 judged rows, 149 remain, on 125 pages; 73 are set aside (68 comparison artefacts of the 215 original rows,
   and the 5 rejected follow-up rows). The 17 rows on pages with a published erratum (item 4) are not in these
   numbers. The renderer and notation rules are deterministic; the page-marker rule is a similarity test. **The public
   scripts do not yet reproduce the whole split.** The public
   [`scripts/vol2_split_artefacts.py`](scripts/vol2_split_artefacts.py) has the comparison-artefact rules (the 68
   rows) only. It does not include the follow-up step: the handling of the p. 497 row (its comments still call it
   "held for follow-up") and of the 7 follow-up rows, including the 5 set aside as rejected by the judges. The script
   that selected and judged the follow-up rows is not public yet. Cleaned-up versions of both will be published later.
6. **Vol III artefact review.** The same kind of review, adapted to DP's text, was run on the 194 Vol III rows that both judges kept: 161 remain, on 111 DP pages, and 33 are set aside, each with a written reason (14 notation representation, 12 residue of DP's in-round markup that our comparison failed to clean, 4 in set-aside classes, 3 not reproduced by a re-run of the current comparison). Every row must now be one that the current comparison script gives as a hunk on which both readers agree and that is not in a set-aside class; this replaces the earlier pp. 1–249 selection with one rule. §8 item 2 stays open, and readers cannot yet re-run the rule themselves. The Vol III split script is not among the public scripts.

**Glyph-matching pilot (not used for any list).** To reduce the number of items that need a person, we are piloting a matcher that compares each disputed mark with PM's own printed glyphs, cut from the Vol I and Vol II scans. At first it was tried on the first batch of review items only and compared with the human answers given at the time: 6, of which 3 were excluded because a display bug affected them, leaving 3. After the matcher missed one of the 3 scored items, two changes were made: a decoding fix (one glyph had no class) and a new rule letting a raised or lowered variant of a glyph count for it. It now runs on every review item. Where it makes a pick, it agrees with the human answer on 176 of 193 items (this counts the items where the box was at another place); on 31 other answered items it makes no pick (30 where it is undecided, and 1 that differs only in spacing, which it sends to a person). That is not yet good enough to replace a person, and its picks are not used for any count or list here.

**The glyph picker in the human check.** The matcher did change how part of the human check was asked. Where the two versions differ in a single character and the matcher had a place for it on the page, the review page showed the printed line with that place boxed and asked what is printed there, with 10 tiles of printed glyphs cut from PM's own pages (never from the item's own page). **On 10 of the 129 the box was at another place**, usually a like sign in a neighbouring line, and the program did not notice ([the items](docs/HUMAN_REVIEW.md#items-shown-at-another-place)). The matcher chose the tiles: its best-scoring glyph classes for the spot, or, on 9 items where the mark in question is missing on one side, those most like the proposed glyph. Each version could be answered: its glyph was put among the ten if it was not there already, or, where a version has nothing at the spot (43 of the 129 items), "No mark here" was offered. The tiles were shown in one fixed grouped order computed from the class names (marks and dots, digits, Latin, Greek, other symbols), never ranked by score, so no machine pick or score was shown; 6 answers, all in the precision sample, were given on an earlier version of the page whose tiles were shuffled by item id instead. Where the box placement was uncertain, the page said so and offered "Box is in the wrong place", which switched the item to the A/B question (used once). The tap was mapped to A, B or neither afterwards, from a private map. (One picker answer, on a sample item (✱50·72), was entered by Claude at the reviewer's request, from the reviewer's own description of the mark as a misprint. It replaced the reviewer's earlier blind answer, "neither", after a discussion that was not blind, in which Claude suggested comparing with ✱50·74 and re-answering and wrongly said that the Michigan copy independently showed the same mark; see [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md). Both answers count against precision. The question about the same mark in the report check was answered after that discussion.) Of the 224 scored answers, 129 came through the picker (64 of the 113 Vol I report checks and 65 of the 111 sample items) and 95 through the A/B question; on 58 of the A/B answers the crop also showed a box placed by the matcher, on 4 of them on another line than the one in question ([docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md)).

## 5. Effort settings (MEASURED)

| Comparison | Measured |
|---|---|
| Codex and Opus effort settings | 2026-10-02 |

**Codex, full-page transcription of the Vol I Introduction (88 pages), measured against the 53 Introduction reference rows (the candidate rows of the Introduction pass; see [docs/STATUS.md](docs/STATUS.md)):**

| effort | reference rows re-found | differences per page | median reasoning tokens per page |
|---|---|---|---|
| unset (default) | 48 / 53 | 2.3 | 155 |
| low | 46 / 53 | 2.0 | 99 |
| medium | 46 / 53 | 2.3 | 705 |
| high | 43 / 53 (2 pages failed) | 2.3 | 1972 |

Two of the 53 could not be found by this measurement in any row: the script skips a difference in spacing only (p. 34) and
the row for p. 73, which was added by hand. Of the 51 that could, the four settings found 48, 46, 46 and 43. The two pages
that failed at `high` have three of the 51, counted as not found.
Caveat: the 53 were identified using the unset-effort reads, which favours that row. Conclusion: on this
reference set, higher effort did not improve recovery. The reference set is not independent of the unset
condition, and recovery is measured as a local context match rather than end-to-end detection, so this is
indicative, not conclusive. OpenAI's documentation gives `medium` as the default (DOCUMENTED). On this
benchmark, unset requests performed similarly to `low`/`medium`. That does not establish what the server actually
does with an unset effort.

**Opus, crop check on 83 blind-spot rows:** `medium` and `high` gave the same verdict on 79 of 83.
The 4 disagreements included 2 of the 4 scan picks that `high` had made, so confirmation stays at `high`.

Claude's default effort for Opus 5.5 is `medium` (DOCUMENTED, Anthropic). The judging calls set the effort
explicitly: the forced choice ([`fc_full.py`](scripts/fc_full.py), `high`) and the crop check
([`bs_check.py`](scripts/bs_check.py), `high` unless `EFFORT` is set). Other Claude calls did not, so they ran
at the default:
- the Opus page reader in [`read_page.sh`](scripts/read_page.sh) (Reader 2 on the Vol I Introduction only);
- the proposition-pass readers, re-reads and Sonnet forced choice (§2), which predate the effort setting;
- the errata formatter [`pg_errata_format.py`](scripts/pg_errata_format.py), which only proposes `old`/`new`
  pairs that deterministic checks then accept or reject (§5b).

## 5b. Reporting format

Every report to Project Gutenberg uses Gutenberg's own preferred errata format
([gutenberg.org/help/errata.html](https://www.gutenberg.org/help/errata.html)):

- Name the title, author and eBook number, and the file reported against. Gutenberg asks for corrections against
  the main source files under "more files", not the generated files. For Vol I that is the MathJax source file
  78050-src.htm, which the ebook's README-math.txt says is kept for applying errata fixes (the main HTML file
  78050-h.htm and its SVG images are generated from it). The audit read the generated HTML version,
  pg78050-images.html, whose formula text is the same apart from `&` being written `&amp;` and a line break inside a
  formula being written as a space. The Vol I report's context lines are copied from 78050-src.htm, and the report
  says where one is not in 78050-h.htm as written.
- For each error, give one context line copied verbatim from that file, long enough to be unique, then `old ==> new`.
- State how the changes were checked, and against which scan. Do not paste whole paragraphs or before-and-after blocks.

PM's formulas are LaTeX: in the source file they are in the text, and in the HTML files in each image's `data-tex`
attribute, so for a formula the context line and the `old ==> new` pair are LaTeX. The image file name is given as
the locator.
For the earlier draft, made against the generated HTML file the audit read, pg78050-images.html, [`scripts/pg_errata_format.py`](scripts/pg_errata_format.py) (with `pg_errata_items.py` and `pg_errata_render.py`) built each entry. A model proposed the minimal `old`/`new` pair; it never decided acceptance. An entry was accepted only after deterministic checks:

- the context occurs in the Gutenberg file;
- `old` occurs exactly once in the context;
- the change does something;
- the context contains no run of spaces (email collapses them).

A context that occurred more than once in the file was lengthened verbatim, a whole LaTeX token at a time, within its own
`data-tex` value until it was unique. In the earlier draft, all 102 entries passed these checks, 4 of them after a hand fix where the formatter gave no
usable change. 10 contexts occurred more than once; 9 were lengthened to be unique. The tenth belongs to ✱60·14
(draft entry 72, held back as H18): inside its own `data-tex` it could only be lengthened across a run of spaces,
which the rule above forbids. The human check confirmed it, and it became entry 67 of the revised draft report,
with a context line that started before the image, at the proposition number. That context was unique in the file
and had no run of spaces, but it broke the rule above (lengthen only within the entry's own `data-tex`); the
entry carried a note about it. One more `old`/`new` pair (entry 48 of the earlier
draft report, entry 58 of the revised one) was widened by hand so that it starts at a whole LaTeX token instead
of inside `\text{Cls}`. It still occurs exactly once in its context.

Of those 102, **22 were held back** from the report until they were checked further
([`scripts/pg_errata_render.py`](scripts/pg_errata_render.py) applies the rule and lists the reasons):
- **20** change only marks in a set-aside class (§3: dots, E! for ∃!, breves and arrows, the inverted D) and
  had neither a crop check nor a later pick of the print by both full-page judges. (One of them, ✱70·01,
  had neither when held back but had such a pick later, together with a look at a crop of the
  scan by Claude, and stayed held back for the human check.) The other 13 entries in these classes do have
  that two-judge pick. The earlier draft report named all 13 and said that none had had a close-up check. The
  revised draft report says, entry by entry, which machine checks each one had,
  including ✱70·01's later checks.
- **1** (✱25·56): the Sonnet judge answered "neither", and no later model check picked the print.
- **1** (✱1·5, a missing ✱ in the label): it had had no dedicated scan check.

The draft report then had 80 entries. One person was then asked about all 102 entries, blind except for draft entry 57
(✱50·72; [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md)). The revised draft report has 96 entries: 76 of the 80, and 20
held-back entries that were moved in. The check confirmed 90 of them; for the other 6 it had shown another place. 1
entry was removed and 5 are held, 3 of these 6 after such a picture
([which](docs/HUMAN_REVIEW.md#items-shown-at-another-place)). The revised introduction said, entry by entry, which
machine checks each one had. [`errata/vol1.md`](errata/vol1.md) lists all 102 entries with their status. The final
report (107 entries) was sent to Project Gutenberg's errata address
([correspondence](errata/vol1.md#correspondence-with-project-gutenberg)).

The final report's context lines (errata/vol1.md, section 2) are in 78050-src.htm's form: formulas are in the text there, so no context
line contains an image tag, and each occurs exactly once in that file. Entry 70 (✱60·14, draft entry 72) has a
context line that starts at the bold proposition number before the formula, because the opening of the formula also
begins ✱60·31's; its note says so. `pg_errata_render.py` wrote the earlier draft from pg78050-images.html: the
"File:" line of its report template names 78050-h.htm, but its context lines, with `&` written `&amp;`, are as they
read in pg78050-images.html. It cannot regenerate the final report, which a later script, not in this repository, writes.

The 327 entries added after the report ([errata/vol1-additions/](errata/vol1-additions/README.md)) use the same format,
and each context line occurs exactly once in 78050-src.htm. That page says
of each group of them how it was found.

## 6. Control group: a regression benchmark

Luc Pommeret's Lean edition of PM ([l-pommeret/Principia-Mathematica](https://github.com/l-pommeret/Principia-Mathematica))
keeps an anomaly register of errors in the digital witnesses that were found independently. We use it as an
**external regression benchmark**, not as a recall estimate: the register is small and selected, and some of
its items helped guide the development of the pipeline (missed Introduction items are why the full-page pass
exists). That repository has no licence, so nothing from the register (entries, identifiers or our per-item
matching table) is reproduced here, and the scoring scripts that read it are not included. Only the
aggregate result is reported, against the register at upstream commit `3fb187a`
([related work](docs/RELATED_WORK.md)) (MEASURED):

- **Errors in the Gutenberg text, Vol I:** all 14 in-scope register items are matched **at the error level**: one of our rows records the same span with the same direction of change. 10 match automatically in a space-free character diff. 4 were judged by Claude reading both records, because the register writes the error differently from our records. 13 were caught by the full-page pass and 1 by the earlier proposition pass, which never covered the Introduction, where 13 of the register's Gutenberg items lie.
- One further register item turned out to be Gutenberg correctly applying one of PM's own published errata. Our own matching item was withdrawn.
- 20 register items concern Wikisource, not Gutenberg, and are out of scope.

Proof-structure findings (citations PM omits, gaps in reconstruction) are compared separately
against our ✱1–✱5 Lean formalization and are outside the scope of this text audit.

## 7. Limitations

- **The human check covers a sample, and one person.** The two-judge filter removes most noise, but artefacts remain: a spot check of Vol I body candidates found bracket, subscript and shifted-line artefacts, 68 of the 215 originally judged Vol II rows were classified as comparison artefacts (§4.5), and on Vol III the same kind of review set aside 33 of 194 (§4.6). The human check, blind except for one mark (see [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md)), measured the precision of the reported differences at 92% for Vol I (76–98%), 96% for Vol II (82–99%) and 91% for Vol III (71–98%), each for the population its sample covers. The 102 Vol I report entries and the 11 Vol I additions were asked about one by one. Rows in neither the report check nor the sample are awaiting human check.
- **15 of the 224 answers were given on a picture of another place** (9 in the report check, 6 in the sample). Our program chose the places. The reviewer used the button for a misplaced box once (p. 73; the item was then asked in the other way) and called two more misplaced in comments (p. 197, and ✱33·62, p. 268), which by our reading are on the right line; the errors on these 15 were not noticed before the answers were scored and the report was sent. The 6 are left out of the precision above. The places are listed in [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md#items-shown-at-another-place); an AI-assisted reading found them, and no person's check at the right places is on record, except of ✱30·12 (entry 31).
- **Items of our own making.** 6 loaded items were false differences created by our own text conversion (LaTeX command names left as letters); they were found by the reviewer and withdrawn, and a guard now refuses such items.
- **One scan: print or scan defect.** We tried the University of Michigan scan as a second, independent copy. It is the same scan as our page images: after registering the two, the leftover local shift is about 0.1 px (MEASURED, standard deviation 0.11–0.14 px on four Vol I–II pages), against about 1 px (1.02 px) between two different physical books. So where a mark is faint or broken, whether the defect is in the print or only in the scan is open. This matters for ✱50·72 (Vol I draft entry 57), which is held. For Vols II and III there are first-edition copies from other physical books on Archive.org (§1), not used yet.
- **Gutenberg's source scan.** Gutenberg's credits say its text was produced from HathiTrust images. Which HathiTrust scan is not yet known; if it is the same scan we read, agreement between Gutenberg and our readings may not be independent evidence. The human check measures the precision of the differences we reported, not errors that both sources share.
- **Coverage gaps.** In the Vol I body, 1,024 Reader-1 hunks on 109 pages had no second reading, and 5 pages were not compared (§2). The Vol I Introduction had Reader 2 on 44 of 88 pages, and no veto.
- **Follow-up of the 1,024 single-reading hunks (the 8 new candidates confirmed by the human check).** The body triage ([`scripts/body_triage.py`](scripts/body_triage.py)) dropped 292 as formatting, set aside 654 in blind-spot classes and dropped 39 long alignment blocks. Both judges ran on the other 39, on 7 pages. 16 were kept: 7 are already in the draft report, 1 is page-marker placement, and 8 are new candidates, listed in [`errata/vol1.md`](errata/vol1.md) §5. These rows had one blind reading plus two judges, not two readings. A stratified two-judge sample of 40 of the 654 blind-spot rows kept 3: 2 page-marker rows misrouted into the blind-spot class, and 1 (✱72·61) already in the earlier lists. None was new; for 0 new in 38 real blind-spot rows, the one-sided 95% upper bound on the new-hit rate is 7.6% (unweighted, small stratified sample, so not a rate for the whole blind-spot class). The 8 new candidates and ✱4·42 were checked with the report entries, and the human check confirmed all of them.
- **Blind-spot rows of kinds the reader writes (the 2 new candidates confirmed by the human check).** Of the rows still set aside as blind-spot after the triage fix below, 76 are of kinds the reader does write (breves, arrows and overlines; inverted commas, ! and ↓; restriction signs on pages where the reader writes them) and were not in the 40-row sample. Both judges ran on them: 5 kept, 3 of them already in the earlier lists and 2 new candidates (✱41·34, p. 332; ✱92·1, p. 602), listed in [`errata/vol1.md`](errata/vol1.md) §5 as N9–N10. Claude looked at the scan crop of each. Both were checked with the report entries, and the human check confirmed them.
- **Triage fix.** The inverted-D blind-spot test in `body_triage.py` did not require a non-empty reading, so it also set aside spans present only in Gutenberg. With the fix, 14 rows of the body pass move (10 to alignment blocks, 4 to the queue); 3 of them are among the 1,024 (now 651 blind-spot, 40 blocks, 41 queued). The 215 body rows and the 8 new candidates are unchanged. Of the 4 newly queued rows, 3 are page-marker placements and 1 (p. 340, ✱43·411, not among the 1,024) was judged by both models and rejected: both picked Gutenberg's text. Counting the 40-row sample and the 76 rows above, 155 of the 1,024 have had both judges and 869 have had no judge (292 formatting, 537 blind-spot, 40 alignment blocks). The public `body_triage.py` does not have this fix yet.
- **Proposition labels.** [`scripts/body_final.py`](scripts/body_final.py) labels each body row with the last proposition cited before it, which is not always the one the row belongs to. ✱4·42 was filed under ✱2·11 that way and relabelled by hand; re-running the public script brings back the ✱2·11 label. Other labels may be wrong too, so the counts of 163 propositions and of 50 rows on already-listed propositions are approximate.
- **The set-aside classes are real error classes too.** A dropped dot can change PM's meaning. They are excluded because the readers cannot be trusted on them, not because they don't matter. Crop checks were used for designated blind-spot rows (§4.3). Some report entries in these classes instead have later full-page checks by both model judges, without a crop check (§5b). Those full-page checks have the limitations described here; the entries were then put to a person (§5b).
- **Shared blind spots.** Except on the Vol I Introduction, both readers are the same model at different efforts. An error the model systematically misreads would be missed by both. A different model family as one reader would reduce this, and it is on the plan.
- **Judge independence.** Opus and Codex are different families, but both see the same full-page image at the same resolution. Fine marks may need the crop check regardless.
- **Edition.** Findings are against the first edition only, with the authors' published errata. Where the second edition (1925–27) differs, that is out of scope; [errata/vol1-additions/](errata/vol1-additions/README.md) gives its readings only for comparison, at its own entries and at ✱14·111, ✱50·72, ✱50·74, ✱72·26, ✱73·14, ✱82·43 and ✱94·63.

## 8. Open items

In priority order:

1. **Human check.** The first one is complete ([docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md)). The entries added after the Vol I report, and the rows in neither the report check nor the sample, are awaiting human check. Still open from the first: the items shown at another place, among them six entries of the report that was sent and three corrections left out after such a picture; the 3 other held Vol I entries; the 3 rejected-stratum rows where the reviewer sided with the print; a real second copy of the print of Vol I (§7); and the use of the ones we know of for Vols II and III (§1).
2. **Vol III review sample.** Applying the current `blind()` to the 139 judged Vol III rows (pp. 1–249) would set aside 45 of them, although all are stored as `agree`; the artefact review now applies one rule to every row (§4.6), and only 3 of those 45 had reached the 194. 9 of the 32 sampled Vol III pipeline-kept items were on rows now set aside: 6 were withdrawn before scoring, and 3 were scored but are kept out of the Vol III estimate.
3. **Published-errata matching can both miss and over-match.** A change with fewer than two characters on both sides together is never matched, such as one character put in or taken out, and other matches use substring containment without a line or proposition anchor. This can miss "delete π" while accepting an unrelated short change on the same page (§4.4 has four cases). A missing errata file is passed over without a word, and its corrections with it. The Vol II and Vol III errata-page rows were instead each classified by Claude against the erratum text (§4.4). For Vol I, differences found by the full-page comparison still rely on the automatic matcher; Claude also compared the published corrections with the ebook directly (§4.4).
4. The Vol I body rows with no second reading (triaged and partly judged, §7; 869 have had no judge), and the 5 pages that were not compared (§2).
5. A lossless comparison record with every exclusion reason; recording both judges' answers and the A/B order on every row; reproducible paths and a dependency manifest.
