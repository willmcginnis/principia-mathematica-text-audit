# Volume I: 18 entries added after the report

**These 18 entries have not been sent to Project Gutenberg, and all of them are
["awaiting human check"](../../docs/GLOSSARY.md).** Project
Gutenberg received the [107-entry report](../vol1.md#2-the-final-report-107-entries), the
[corrected source file](../vol1-corrected-source/README.md) and the
[diff against the original](../vol1-source-changes.diff). None of them includes these 18 changes.

The entries continue the report's numbering, 108 to 125, and use its format: a context line that occurs exactly once
in 78050-src.htm, then "old ==> new", the change to make inside that line. Claude found them and read each one on the
page images. They are of two kinds:

- **8 entries (108 to 114 and 124) are Whitehead and Russell's own published corrections**, which the ebook lacks or
  has only in part. They come from 7 published errata; entries 110 and 111 belong to the same one.
- **10 entries (115 to 123 and 125) are transcription differences**, like those of the report: the ebook differs
  from the 1910 print, and no published erratum covers the difference.

[`changes.diff`](changes.diff) has the 16 lines they change. It applies on top of the corrected file that was sent
([below](#applying-them)).

## The published errata and the ebook

The authors' errata for Volume I are in three places: the Errata page of Vol. I (1910); the "Additional Errata to
Volume I" in Vol. II (1912), p. [viii]; and the "Additional Erratum to Volume I" in Vol. III (1913), p. x
([page image, University of Michigan](https://quod.lib.umich.edu/cgi/t/text/api/tile/umhistmath:aat3201.0003.001:00000016/full/full/0/default.jpg)).
The ebook's transcriber's notes say that all items in the errata of all three volumes have been applied. Claude
compared every correction in the three lists with 78050-src.htm and with the 1910 page. Of the 50, the ebook has 42
in full, 6 in part, and 2 not at all:

| List | Corrections | In full | In part | Not at all |
|---|---|---|---|---|
| Vol. I, Errata | 13 | 12 | 1: p. 14, line 2 (entry 108) | 0 |
| Vol. II, Additional Errata to Volume I | 36 | 30 | 5: ✱31·16 (109), ✱40·69 (110 and 111), ✱71·25, 2nd line (112), ✱93·36 (114), ✱81·23 (124) | 1: ✱14·111 ([left out here](#left-out-the-erratum-for-14111)) |
| Vol. III, Additional Erratum to Volume I | 1 | 0 | 0 | 1: p. 574, line 8 (entry 113) |

Each correction is counted as the lists print it, with the corrections to separate lines of the demonstration of
✱71·25 counted one by one. The Errata page of Vol. I adds to its correction for p. 218 that the same error, a lost dot
over Λ, "is liable to occur elsewhere". It names no other place, and none was looked for.

<details>
<summary>The 42 that the ebook has in full</summary>

- **Vol. I, Errata (12):** p. 14, line 7; p. 15; p. 34, line 15; p. 68; p. 86; p. 91; p. 103, lines 7 and 25;
  p. 218; p. 382; p. 487; p. 503.
- **Vol. II, Additional Errata to Volume I (30):** p. 5; p. 34, line 20; p. 36; p. 44; ✱2·52, p. 112; ✱5·11 and
  ✱5·12, p. 129; ✱10·23, p. 144; p. 157; ✱23·81, p. 228; ✱25·37 and ✱25·412, p. 242; the note to ✱32·35, p. 259;
  ✱33·16, p. 263; ✱33·26, p. 265; ✱34·6, p. 275; p. 289, 1st line (✱35·89); ✱40·18, p. 322; ✱55·224, p. 387;
  ✱55·281, p. 388; ✱60·53, p. 410; ✱71·25, p. 453, 1st, 3rd, 6th and 7th lines; ✱72·16, p. 465; ✱73·44, p. 483;
  ✱73·511, p. 485; ✱91·33, p. 592; ✱95·21, p. 628.

</details>

## Published corrections (entries 108 to 114 and 124)

At six of these eight places the ebook keeps the uncorrected reading, which is what the 1910 print has, so comparing
the ebook with the scan does not find them. At the other two, entries 108 and 112, the ebook made the correction
with one letter missing or wrong.

```text
108. Introduction, p. 14, text (no image)
case—so our axiom allow us to infer—if both
allow us ==> allows us
(Errata, Vol. I, "p. 14, line 2, for 'states' read 'allows us to infer.'" The ebook applied it without the final s)

109. *31·16, p. 253, images/2533.svg
[\text{*21·35}] & \equiv.x
\text{*21·35} ==> \text{*23·35}
(Additional Errata, Vol. II, "p. 253, 2nd and 4th lines of Dem. of *31·16, for '*21·35' read '*23·35.'" The ebook has it in the 2nd line; this is the 4th)

110. *40·69, p. 329, images/3561.svg
pʻ \overrightarrow{P} ʻʻ \alpha &\qquad \text{(1)}
\overrightarrow{P} ==> \overleftarrow{P}
(Additional Errata, Vol. II, "p. 329, in *40·69, Dem.," for P with a right arrow read P with a left arrow "(3 times)." The ebook has it at the end of line (2). This entry corrects the end of line (1), and entry 111 the first occurrence in line (2))

111. *40·69, p. 329, images/3561.svg
\exists! \alpha . \exists! pʻ \overrightarrow{P} ʻʻ \alpha
\overrightarrow{P} ==> \overleftarrow{P}
(the same erratum, first of the two places in line (2))

112. *71·25, p. 453, images/5163.svg
.\supset.y=z.uRy.vRv.
vRv ==> vRz
(Additional Errata, Vol. II, "p. 453, in *71·25, Dem.," 2nd line, read "uRy . ySx . vRz . zSx . ⊃ . y = z . uRy . vRz." The ebook applied it, with the last letter wrong)

113. Part II, Summary of Section E, p. 574, images/6568.svg
\text{ sm } pʻ\text{ᗡ}ʻʻ(S\mid R)
ʻʻ(S ==> ʻʻ\text{Pot}ʻ(S
(Additional Erratum to Volume I, Vol. III, p. x, "p. 574, line 8." The ebook has Pot on both sides in *94·53 and *94·54, and in the display after this one)

114. *93·36, p. 614, images/7065.svg
x\in \overrightarrow{B}ʻP.xR_{\unicode{x2217}}y:
xR_ ==> xP_
(Additional Errata, Vol. II, "p. 614, in *93·36, Dem., for 'R' read 'P' throughout." The ebook has P in the other lines; this is the line citing *91·55)

124. *81·23, p. 522, images/5990.svg
\text{D}ʻR-\iotaʻ\overrightarrow{R}ʻy
\overrightarrow{R} ==> R
(Additional Errata, Vol. II, "p. 522, in *81·23, enunciation and 2nd line of Dem., for" R with a right arrow "read 'R.'" The ebook has it in the 2nd line of Dem.; this is the enunciation)
```

| Entry | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 108 | "states", p. 14 (DjVu page 36) | "allows us to infer", p. 13 |
| 109 | ✱21·35, p. 253 (DjVu page 275) | ✱23·35, p. 239 |
| 110, 111 | P with a right arrow, p. 329 (DjVu page 351) | P with a left arrow, p. 313 |
| 112 | "xRy . ySu . xRz . zSv . ⊃ . y = z . ySu . zSv", p. 453 (DjVu page 475) | "uRy . ySx . vRz . zSx . ⊃ . y = z . uRy . vRz", p. 433 |
| 113 | no "Pot" on the right, p. 574 (DjVu page 596) | "Pot" on the right, p. 547 |
| 114 | R, p. 614 (DjVu page 636) | P, p. 586 |
| 124 | R with a right arrow, p. 522 (DjVu page 544) | R without an arrow, p. 499 |

The scan of the 1910 print is the one the report names. For all 18 entries the second edition was read in two scans:
one of a copy whose title page is dated 1925 ([Internet Archive](https://archive.org/details/dli.ernet.247278)) and
one of the 1963 impression. Both have the readings given here. Volume I is reset in that edition, so its page numbers
differ.

## Transcription differences (entries 115 to 123 and 125)

These were found while reading ✱31·16 and ✱40·69, which entries 109 to 111 correct, and the paragraph that follows
✱40·69. The second edition agrees with the 1910 print at all ten (its pp. 239 and 313).

```text
115. *31·16, p. 253, images/2533.svg
\equiv.{\sim}{x(\text{Cnv}ʻP)y}.
{x(\text{Cnv}ʻP)y} ==> \{x(\text{Cnv}ʻP)y\}
(the print has curly brackets here; unescaped, they do not show)

116. *31·16, p. 253, images/2533.svg
x{\dot{-}(\text{Cnv}ʻP)}y
{\dot{-}(\text{Cnv}ʻP)} ==> \{\dot{-}(\text{Cnv}ʻP)\}
(the same, in the next line)

117. *40·69, p. 329, images/3561.svg
\alpha .\supset. \exists! P . \exists!
\exists! P ==> \dot{\exists}! P
(line (1); the print has a dot over the ∃ before "! P", as in the statement of *40·69)

118. *40·69, p. 329, images/3561.svg
\supset: \exists! P. \supset.
\exists! P ==> \dot{\exists}! P
(the same, line (3))

119. *40·69, p. 329, images/3561.svg
\supset \vdash: \exists! P . \exists!
\exists! P ==> \dot{\exists}! P
(the same, line (4))

120. Paragraph after *40·69, p. 329, images/3562.svg
<p>The above propositions concerning \(pʻ\overrightarrow{P}ʻʻ\beta\)
{P} ==> {R}
(the print has R in this paragraph, not P)

121. Paragraph after *40·69, p. 329, images/3563.svg
and \(pʻ\overleftarrow{P}ʻʻ\beta\) of course
{P} ==> {R}
(the same)

122. Paragraph after *40·69, p. 329, images/3564.svg and images/3565.svg
\(sʻ\overrightarrow{P}ʻʻ\beta\) and \(sʻ\overleftarrow{P}ʻʻ\beta\)
\overrightarrow{P}ʻʻ\beta\) and \(sʻ\overleftarrow{P} ==> \overrightarrow{R}ʻʻ\beta\) and \(sʻ\overleftarrow{R}
(the same, both formulas)

123. Paragraph after *40·69, p. 329, images/3562.svg and images/3563.svg
\(pʻ\overrightarrow{P}ʻʻ\beta\) and \(pʻ\overleftarrow{P}ʻʻ\beta\)
\overrightarrow{P}ʻʻ\beta\) and \(pʻ\overleftarrow{P} ==> \overrightarrow{R}ʻʻ\beta\) and \(pʻ\overleftarrow{R}
(the same, both formulas; the images are those of entries 120 and 121, used again)

125. *40·69, p. 329, images/3560.svg
Cʻ \overrightarrow{P} \cap pʻ \overrightarrow{P} ʻʻ \alpha .\equiv. \dot{\exists}! P . \exists! pʻ \overrightarrow{P}
Cʻ \overrightarrow{P} \cap pʻ \overrightarrow{P} ʻʻ \alpha .\equiv. \dot{\exists}! P . \exists! pʻ \overrightarrow{P} ==> Cʻ P \cap pʻ \overleftarrow{P} ʻʻ \alpha .\equiv. \dot{\exists}! P . \exists! pʻ \overleftarrow{P}
(the statement of the proposition; the ebook has a right arrow over P in three places, and the print has no arrow over the first and left arrows over the other two)
```

One more difference in ✱40·69 is known and is not an entry, because it is in dots only: in the line of the
demonstration that cites ✱40·6, the ebook has `⊢ : α = Λ ⊃ :` and the print has `⊢ :. α = Λ . ⊃ :`. The propositions
named on this page were not compared with the print line by line, so there may be others.

## Left out: the erratum for ✱14·111

This published correction is not in the ebook and is not proposed here, because applying it as printed does not give
the formula the proof needs. The last line of the demonstration of ✱14·111 (p. 184, images/1652.svg) has "x = c"
twice in the 1910 print and in the ebook:

`(∃b, c) : φx . ≡ₓ . x = c : ψx . ≡ₓ . x = c : f(b, c)`

The "Additional Errata to Volume I" in Vol. II say, "p. 184, last line of *Dem.* of ✱14·111, for second 'x = c' read
'x = b.'" The second edition (p. 176, read in both scans) does that, and prints "x = c" for φ and "x = b" for ψ. The
statement of ✱14·111 has them the other way round, "x = b" for φ and "x = c" for ψ, and so does the line of the
demonstration just before. To agree with them it is the first "x = c" of the last line that has to become "x = b".

## Applying them

[`changes.diff`](changes.diff) is made against [the corrected file that was sent](../vol1-corrected-source/78050-src.htm).
From the root of this repository, this writes a copy with all 125 entries applied:

```sh
patch -o 78050-src-with-additions.htm errata/vol1-corrected-source/78050-src.htm errata/vol1-additions/changes.diff
```

[`scripts/apply_report_to_source.py`](../../scripts/apply_report_to_source.py), run with `--with-additions` on
Project Gutenberg's original 78050-src.htm, gives the same 2,349,405 bytes, with sha256
`cea339bb0a5033e93c40bfcfb3cb5899ab837c55f0ff8dd08960b29dbaaa53e6`. That copy is not kept in this repository. None of
the 16 lines is among the 107 the report changes, so the two sets can be applied in either order.
