# Principia Mathematica text audit: errata tracker

> **Work in progress.** The first human check is complete: one person checked every Vol I report
> entry, and a stratified sample of the pipeline's candidates, against the scan, blind (one sample answer was
> not; see below). Its results are below.
> Rows that were not in that check are model-pipeline output, awaiting human check. The Vol I report (107
> entries) has been sent to Project Gutenberg's errata address. Project Gutenberg asked for and received a
> corrected source file, and has not yet applied the changes to the ebook
> ([correspondence](errata/vol1.md#correspondence-with-project-gutenberg)). Nothing else has been reported
> upstream yet.

This project checks the digital texts of Whitehead & Russell's *Principia Mathematica* (first edition,
1910–1913) against page images of the printed books. Project Gutenberg published Volume I (#78050) and
Volume II (#78255) in 2026, and Distributed Proofreaders (DP) is still preparing Volume III. They are careful
LaTeX transcriptions of a very hard typesetting job: dense dot-punctuated logic, arrows over letters, inverted
glyphs, hand-set subscripts. Small discrepancies can remain despite careful proofreading. This audit tries to
find them systematically. Each page is read blind by AI models and compared with the digital text, after
applying the normalization rules described in [METHODOLOGY.md](METHODOLOGY.md). Selected disagreements are
then judged against the print. What survives, once a person has checked it, goes back to the people who
maintain the texts. This repository tracks what has been found so far.

**Everything here is provisional and will change as the review continues.**

## Status at a glance

<!-- generated:readme-status:start -->
| Volume | Digital text | Candidates | Checked by a person | Sent upstream | List |
|---|---|---|---|---|---|
| **I** (1910) | Gutenberg #78050 | final report of 107 entries (the 96 of the revised draft report and the 11 confirmed additions, merged); [327 entries added later](errata/vol1-additions/README.md), read by AI models, awaiting human check; other candidates counted in [docs/STATUS.md](docs/STATUS.md) | all 102 entries of the earlier draft and the 11 additions, one by one; body and Introduction rows by a sample, precision 93% (78–98%). Body and Introduction rows in neither check, and the 327 entries added later, are awaiting human check | final report sent to Project Gutenberg's errata address, with a corrected source file; not yet applied to the ebook. The entries added later have not been sent | [errata/vol1.md](errata/vol1.md) |
| **II** (1912) | Gutenberg #78255 | 156 candidates; 3 published errata that appear not to have been applied | sample only, precision 94% (80–98%); the other rows are awaiting human check, and the 3 errata await human confirmation | not reported | [errata/vol2.md](errata/vol2.md) |
| **III** (1913) | DP, in progress | 161 candidates on 111 DP pages | sample only, precision 91% (72–98%); the other rows are awaiting human check | not yet; will go to DP through their process | counts only (DP text unpublished) |

<sub>Generated from `data/audit.json` by `tools/render.py`.</sub>
<!-- generated:readme-status:end -->

The full status, stage by stage and with every count and caveat, is in [docs/STATUS.md](docs/STATUS.md).

## Where to find things

| Page | What it holds | Changes |
|---|---|---|
| [errata/vol1.md](errata/vol1.md) | every Vol I report entry with its human-check status, the final report as sent, the confirmed additions, and the correspondence with Project Gutenberg | when an entry's status changes or Project Gutenberg answers |
| [errata/vol1-additions/](errata/vol1-additions/README.md) | Vol I entries added after the report: read by AI models, awaiting human check, not sent | when an entry is added or checked |
| [errata/vol2.md](errata/vol2.md) | Vol II candidates, unapplied published errata and set-aside rows | when a row or its status changes |
| [docs/STATUS.md](docs/STATUS.md) | the detailed status, stage by stage and volume by volume, with every count and caveat | with each routine update |
| [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md) | the human check: procedure, results by volume, withdrawn items, sample design | when the human check changes |
| [METHODOLOGY.md](METHODOLOGY.md) | method and limitations; the code is in [scripts/](scripts/) (see [scripts/README.md](scripts/README.md) for what is missing) | when the method changes |
| [docs/GLOSSARY.md](docs/GLOSSARY.md) | terms used on these pages | rarely |
| [docs/RELATED_WORK.md](docs/RELATED_WORK.md) | related work and credits | rarely |
| [docs/MAINTAINING.md](docs/MAINTAINING.md) | what an update touches, and how the generated tables and charts are made | rarely |
| [data/audit.json](data/audit.json) | every figure the generated tables and charts show, with where each comes from | with each routine update |
| [CHANGELOG.md](CHANGELOG.md) | what changed | with every change a reader would notice |

The Lean formalization is in the companion repository
[principia-mathematica-lean](https://github.com/willmcginnis/principia-mathematica-lean).

## How it works

The full-page pipeline aims to transcribe each printed page **blind** twice, without the existing digital text.
Coverage is complete for Vols II–III and partial for Vol I (see [docs/STATUS.md](docs/STATUS.md)). For most of the audit the
two readers are the same Codex model at two effort settings; the Vol I Introduction used Claude Opus as the
second reader. A comparator lines their readings up against the digital text after applying the normalization
rules described in [METHODOLOGY.md](METHODOLOGY.md) (LaTeX mapped to Unicode, whitespace removed, and some
notation differences set aside). Those rules have known gaps. Where both blind readers agree with each other
and disagree with the digital text, Claude Opus is shown the page image and the two competing readings in
random order. It answers in one line which one matches the print (the **forced choice**). A second judge,
Codex, then answers the same question independently and can **veto** the row. Known systematic blind spots
(PM's dots, the inverted D, arrows over letters, capital vs. small subscripts) are **set aside** rather than
guessed at. Coverage gaps, also described there, leave some disagreements unjudged. As an external
**regression benchmark**, all 14 in-scope Gutenberg items in Luc Pommeret's independently compiled anomaly
register for Vol I are matched at the error level. The register is too small, and too involved in the
pipeline's development, to give a recall estimate. Details and limitations: [METHODOLOGY.md](METHODOLOGY.md).

## Human review

**The first human check is complete.** One person answered all 224 active items on a private review page: the 102
entries of the earlier Vol I draft and its 11 additions, one by one, and a stratified sample of 111 items drawn from
the pipeline's candidates and from rows the first judge rejected, against the scan. The [entries added after the final report](errata/vol1-additions/README.md) are
awaiting human check. The check was blind, with one exception: one scored sample answer (✱50·72, p. 355) is not blind. The
method used to calculate the intervals was chosen when the answers were scored, although
the published sample plan had promised to state it before any answers were scored. The plan also allowed 32 more items for a volume whose result was
"borderline" and promised to define that word before scoring; it was never defined, and no items were added on
that ground. These points are described in full, with the
procedure, the withdrawn items and the sample design, in [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md).

<!-- generated:readme-precision:start -->
All three volumes together: precision **93%** (85–97%) from 86 scored items, on the 574 rows the sample covers. By volume, with the population each estimate covers: [docs/HUMAN_REVIEW.md](docs/HUMAN_REVIEW.md#results).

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
  [errata/vol1.md](errata/vol1.md), confirmed by the human check; in the report sent to Project Gutenberg).
- **✱4·42 (p. 124).** The replay independently re-found the citation `⊢ . ✱3·26 .` that the print has on *Dem.*
  line (2) and the ebook omits. It is already one of the 215 Vol I body rows, so it is not counted again. The
  human check confirmed it; it is entry 9 of the final report sent to Project Gutenberg
  ([errata/vol1.md §4](errata/vol1.md#4-found-by-the-lean-replay-confirmed-by-the-human-check)).

## How this was made

This is a human-directed project carried out with heavy AI assistance.
Will McGinnis set the goals, made the judgement calls, and reviews what goes out. The
transcription, comparison, adjudication and most of the code were done by AI models working
under that direction:

- **Claude (Anthropic)**, Opus 5.5: orchestration, code, the forced-choice image checks, the readings of the
  earlier Vol I proposition pass, and these documents. Claude Sonnet 5.5 was a judge in that earlier pass.
- **OpenAI Codex**: the blind page readings and the independent veto judge.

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

To report a discrepancy against the scans, see [CONTRIBUTING.md](CONTRIBUTING.md). Every errata entry is checked
by a person against the scan before it is submitted, and please do not paste unposted Distributed Proofreaders
text into issues.

## Repository layout

```
README.md             this file: what the audit is, status, links
CHANGELOG.md          dated changes
CONTRIBUTING.md       how to report a discrepancy
CITATION.cff          how to cite
METHODOLOGY.md        the pipeline, its parameters, the control group, and the limitations
docs/STATUS.md        the detailed status, volume by volume
docs/HUMAN_REVIEW.md  the human check: procedure, results, withdrawn items, sample design
docs/MAINTAINING.md   what an update touches, and how the generated tables and charts are made
docs/charts/          the two charts, each as a light and a dark SVG, drawn by tools/render.py
docs/GLOSSARY.md      terms used on these pages
docs/RELATED_WORK.md  related work and credits
errata/README.md      what is in errata/, with links
errata/vol1.md        Vol I: all 102 drafted entries with their human-check status, the final report (107 entries: the 96 of the revised draft report and the 11 confirmed additions, merged), the 6 not in it, and the 11 additions (1 body row re-found by the Lean replay, 10 new candidates), and the correspondence with Project Gutenberg
errata/vol1-source-changes.diff  Vol I: diff between Project Gutenberg's original 78050-src.htm and the corrected file written by scripts/apply_report_to_source.py (107 changed lines)
errata/vol1-corrected-source/    Vol I: Project Gutenberg's 78050-src.htm with the 107 entries applied (a snapshot made for Project Gutenberg's errata process), and a note on what it is
errata/vol1-additions/           Vol I: the entries added after the report (published corrections the ebook lacks or has only in part, and transcription differences), awaiting human check and not sent, with a diff that applies on top of the corrected file
errata/vol2.md        Vol II: published errata apparently not applied, the 156 candidates, and the 73 set-aside rows; sample-checked, rows awaiting human check
scripts/              the code for the Vol I and Vol II pipeline (see scripts/README.md for what is missing)
scripts/doc_hygiene.py           the documentation check: notes recording an edit, dates outside the tables that may carry one, and principles stated away from their home without a link
.github/workflows/check.yml      runs both checks on every push and pull request
data/audit.json       every figure the generated tables and charts show, with where each comes from
tools/render.py       writes the generated tables and the charts from data/audit.json; --check checks them
tools/charts.py       draws the charts
```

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
