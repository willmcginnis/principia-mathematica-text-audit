# Principia Mathematica text audit: errata tracker

This project checks the digital texts of Whitehead & Russell's *Principia Mathematica* (first edition,
1910–1913) against page images of the printed books, and lists the places where they differ. Project Gutenberg
published Volume I (#78050) and Volume II (#78255) in 2026, and Distributed Proofreaders (DP) is still preparing
Volume III. They are careful LaTeX transcriptions of a very hard typesetting job: dense dot-punctuated logic,
arrows over letters, inverted glyphs, hand-set subscripts. Small discrepancies can remain despite careful
proofreading.

AI models read the page images without seeing the digital text, and a program compares their readings with it.
Selected disagreements are then judged against the print. What survives goes to a person for a check, and then back to
the people who maintain the texts. Not every page has had the same reading: some pages of Volume I were read once
instead of twice, and five were not compared ([which pages](METHODOLOGY.md#2-blind-reading)).

**This is work in progress, and everything here is provisional.** So far:

<!-- generated:readme-summary:start -->
- **107 entries for Volume I have been sent to Project Gutenberg**, with a corrected source file that it asked for. It has not yet applied the changes to the ebook ([correspondence](errata/vol1.md#correspondence-with-project-gutenberg)). A person confirmed 101 of them one by one. For the other 6 our program showed the reviewer another place on the page; our AI-assisted reading of the scan since then bears them out ([which](errata/vol1.md#entries-1-34-35-90-94-and-97)).
- **327 more entries for Volume I, added since, were read by AI models and no person has checked them as entries.** (A few of their places were in the precision sample.) They are awaiting human check and have not been sent, and [their list](errata/vol1-additions/README.md) is not complete.
- **The candidates in Volumes II and III** were checked by a person in a sample only. None of them has been reported.
<!-- generated:readme-summary:end -->

## Status at a glance

In the table, **precision** is the share of the sampled candidates where the reviewer also read the print as the
pipeline did, weighted by kind of difference, with its 95% interval in brackets
([how it was measured](docs/HUMAN_REVIEW.md#results)).

<!-- generated:readme-status:start -->
| Volume | Digital text | Candidates | Checked by a person | Sent upstream | List |
|---|---|---|---|---|---|
| **I** (1910) | Gutenberg #78050 | final report of 107 entries; [327 entries added later](errata/vol1-additions/README.md); other candidates counted in [docs/STATUS.md](docs/STATUS.md) | the 102 entries of the earlier draft and the 11 additions, one by one, but 9 of the 102 on a picture of [another place](docs/HUMAN_REVIEW.md#items-shown-at-another-place); body and Introduction rows by a sample, precision 92% (76–98%). Body and Introduction rows in neither check, and the 327 entries added later, are awaiting human check | final report sent to Project Gutenberg's errata address, with a corrected source file; not yet applied to the ebook. The entries added later have not been sent | [errata/vol1.md](errata/vol1.md) |
| **II** (1912) | Gutenberg #78255 | 156 candidates; 5 published errata that appear not to have been applied, or only in part | sample only, precision 96% (82–99%); the other rows are awaiting human check, and the 5 errata await human confirmation | not reported | [errata/vol2.md](errata/vol2.md) |
| **III** (1913) | DP, in progress | 161 candidates on 111 DP pages | sample only, precision 91% (71–98%); the other rows are awaiting human check | not yet; will go to DP through their process | counts only (DP text unpublished) |

<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>
<!-- generated:readme-status:end -->

The full status, stage by stage and with every count and caveat, is in [docs/STATUS.md](docs/STATUS.md).

## Where to find things

| Page | What it holds |
|---|---|
| [errata/vol1.md](errata/vol1.md) | Vol I: every report entry with its human-check status, the final report as sent, the confirmed additions, and the correspondence with Project Gutenberg |
| [errata/vol1-additions/](errata/vol1-additions/README.md) | Vol I: the entries added after the report, read by AI models, awaiting human check, not sent |
| [errata/vol2.md](errata/vol2.md) | Vol II: candidates, unapplied published errata and set-aside rows |
| [errata/README.md](errata/README.md) | what else is in `errata/`: the corrected Vol I source file and the diffs |
| [docs/STATUS.md](docs/STATUS.md) | the detailed status, stage by stage and volume by volume, with every count and caveat |
| [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md) | the human check: procedure, results by volume, the items shown at another place, withdrawn items, sample design |
| [METHODOLOGY.md](METHODOLOGY.md) | method, parameters, control group and limitations; the code is in [scripts/](scripts/) (see [scripts/README.md](scripts/README.md) for what is missing) |
| [docs/GLOSSARY.md](docs/GLOSSARY.md) | terms used on these pages |
| [docs/RELATED_WORK.md](docs/RELATED_WORK.md) | related work and credits |
| [CHANGELOG.md](CHANGELOG.md) | what changed |
| [CONTRIBUTING.md](CONTRIBUTING.md) | how to report a discrepancy |
| [docs/MAINTAINING.md](docs/MAINTAINING.md) | for whoever updates these pages: what an update touches, the data file, the tools and the checks |

The Lean formalization is in the companion repository
[principia-mathematica-lean](https://github.com/willmcginnis/principia-mathematica-lean).

## How it works

The full-page pipeline aims to transcribe each printed page **blind** twice, without the existing digital text. The
readings are complete for Vols II–III and partial for Vol I (see [docs/STATUS.md](docs/STATUS.md)). For most of the
audit the two readers are the same Codex model at two effort settings; the Vol I Introduction used Claude Opus as the
second reader. A comparator lines their readings up against the digital text after applying the normalization rules
described in [METHODOLOGY.md](METHODOLOGY.md) (LaTeX mapped to Unicode, whitespace removed, and some notation
differences set aside). Those rules have known gaps. Where both blind readers agree with each other and disagree with
the digital text, Claude Opus is shown the page image and the two competing readings in random order. It answers in
one line which one matches the print (the **forced choice**). A second judge, Codex, then answers the same question
independently and can **veto** the row. Known systematic blind spots (the inverted D, arrows over letters, capital vs.
small subscripts, and in Vols II–III PM's dots) are as a rule **set aside** rather than guessed at, and curly brackets
are not compared at all. Coverage gaps, also described there, leave some disagreements unjudged. As an external
**regression benchmark**, all 14 in-scope Gutenberg items in Luc Pommeret's independently compiled anomaly register
for Vol I are matched at the error level. The register is too small, and too involved in the pipeline's development,
to give a recall estimate. Details and limitations: [METHODOLOGY.md](METHODOLOGY.md).

## Human review

**The first human check is complete.** One person was asked about the 102 entries of the earlier Vol I draft and its 11
additions one by one, each time with a picture from the scan. The same person answered a stratified sample of 111 items
drawn from the pipeline's candidates and from rows the first judge rejected. That makes 224 items, all answered on a
private review page. The [entries added after the final report](errata/vol1-additions/README.md) are awaiting
human check as entries; a few of their places were in the sample.

**For 15 of the 224 our program showed the reviewer another place than the one in question**, a neighbouring line in
most cases. This was found after the report was sent. 9 of the 15 are among the 102 entries: 6 of these are in the
report that was sent, and 3 were left out of it after the answers to such pictures. By our AI-assisted reading of the
scan since then, the print has the correction at all 9; no person's check at their own places is on record. The other
6 are in the sample, and are left out of the precision below. [The
list](docs/HUMAN_REVIEW.md#items-shown-at-another-place) has every one of them.

Of the other 93 draft entries 90 were confirmed and 3 are held, because the reviewer could not confirm them; all 11
additions were confirmed.

The check was blind, except for one mark (✱50·72, p. 355): the scored sample answer about it is not blind, and the
question about it in the report check came after the same discussion. The method used to
calculate the intervals was chosen when the answers were scored, although the published sample plan had promised to
state it before any answers were scored. The plan also allowed 32 more items for a volume whose result was
"borderline" and promised to define that word before scoring; it was never defined, and no items were added on that
ground. These points are described in full, with the procedure, the withdrawn items and the sample design, in
[docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md).

<!-- generated:readme-precision:start -->
All three volumes together: precision **93%** (84–97%) from 80 scored items, on the 574 rows the sample covers; 6 more items, whose picture was at another place, are left out. By volume, with the population each estimate covers: [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md#results).

<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>
<!-- generated:readme-precision:end -->

Candidates covered by neither the sample nor the individual report checks are still awaiting human check.

## Lean formalization

A companion project formalizes part of PM in Lean 4 as a deep embedding (PM's formulas are a data type inside
Lean). It is public at [principia-mathematica-lean](https://github.com/willmcginnis/principia-mathematica-lean) (MIT OR Apache-2.0), so its proofs can be checked by building it;
its results are reported by the author. What it proves and from which rules, how closely its proofs follow PM's,
and a comparison with other formalizations of PM are kept there, in one copy; [docs/STATUS.md](docs/STATUS.md#lean-formalization)
links them at the commit this audit cites, with the apparent slips in the 1910 print that its proofs found.

What it contributed to this audit:

- **✱1·4.** The author reports that Gutenberg #78050's transcription (`p ∨ q . ⊃ . p ∨ p`) is not derivable in
  the embedded proof system, on the basis of a checked countervaluation. The 1910 print has `q ∨ p` (entry 1 in
  [errata/vol1.md](errata/vol1.md), in the report sent to Project Gutenberg; the crop shown in the human check
  [did not have the line](docs/HUMAN_REVIEW.md#items-shown-at-another-place)).
- **✱4·42 (p. 124).** The replay independently re-found the citation `⊢ . ✱3·26 .` that the print has on *Dem.*
  line (2) and the ebook omits. It is already one of the 215 Vol I body rows, so it is not counted again. The
  human check confirmed it; it is entry 9 of the final report sent to Project Gutenberg
  ([errata/vol1.md §4](errata/vol1.md#4-found-by-the-lean-replay-confirmed-by-the-human-check)).

## How this was made

This is a human-directed project carried out with heavy AI assistance.
Will McGinnis set the goals, made the judgement calls, and reviews what goes out. The
transcription, comparison, adjudication and most of the code were done by AI models working
under that direction:

- **Claude (Anthropic)**, first Opus 5.5, now Opus 5.6: orchestration, code, the forced-choice image checks, the
  readings of the earlier Vol I proposition pass, the entries added after the Vol I report, each read on the page
  image, and these documents. Claude Sonnet 5.5 was a judge in the earlier proposition pass.
- **OpenAI's models**: with Codex, the blind page readings and the independent veto judge. An OpenAI model also read
  the demonstrations in large parts of Volume I for lines that are false, which led to some of the later entries
  ([which](errata/vol1-additions/README.md#in-the-summary-of-30-and-in-32-to-38-entries-289-to-327)).

The methodology was also checked by an external model review. Model output is treated as evidence, not as truth
([METHODOLOGY.md](METHODOLOGY.md)).

## Related work and credits

This audit stands on other people's work, and several of them found things first. Above all, **Project
Gutenberg** and the **Distributed Proofreaders** volunteers, whose transcriptions are the object of study. Every
error report here is offered as a contribution to their work, not a criticism of it. Luc Pommeret's independently
compiled anomaly register is our regression benchmark, and Travis / Impression Editions' Gerrata is independent
prior art for the same idea. Page images: Wikimedia Commons (Vols I–II) and the University of Michigan Historical
Mathematics Collection via HathiTrust (Vol III). The full list, with links, is in
[docs/RELATED_WORK.md](docs/RELATED_WORK.md).

## Contributing

To report a discrepancy against the scans, see [CONTRIBUTING.md](CONTRIBUTING.md), which also says how an entry is
checked before it is submitted. Please do not paste unposted Distributed Proofreaders
text into issues.

## How to cite

See [CITATION.cff](CITATION.cff) (GitHub offers it as "Cite this repository"):

> Will McGinnis, *Principia Mathematica text audit: errata tracker*.
> https://github.com/willmcginnis/principia-mathematica-text-audit

Because everything here will change, please cite a specific commit.

## License

Code is under the [MIT License](LICENSE). Our own documentation and data are released into the public domain
under [CC0 1.0](LICENSE-DOCS). The Gutenberg text quoted in the errata lists is from Project Gutenberg ebooks of works in the public domain in the
United States, and so is the corrected copy of one source file in
[errata/vol1-corrected-source/](errata/vol1-corrected-source/README.md), whose note says what applies to a file
that still carries Project Gutenberg's name.
*Principia Mathematica* itself (1910–1913) is in the public domain in the United States.
