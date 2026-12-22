# Volume I: 41 entries added after the report

**These 41 entries have not been sent to Project Gutenberg. As entries, all of them are
["awaiting human check"](../../docs/GLOSSARY.md).** Project
Gutenberg received the [107-entry report](../vol1.md#2-the-final-report-107-entries), the
[corrected source file](../vol1-corrected-source/README.md) and the
[diff against the original](../vol1-source-changes.diff). None of them includes these 41 changes.

The entries continue the report's numbering, 108 to 148, and use its format: a context line that occurs exactly once
in 78050-src.htm, then "old ==> new", the change to make inside that line. Claude put them together and read each
one on the page images. They are of two kinds:

- **8 entries (108 to 114 and 124) are Whitehead and Russell's own published corrections**, which the ebook lacks or
  has only in part. They come from 7 published errata; entries 110 and 111 belong to the same one.
- **33 entries (115 to 123 and 125 to 148) are transcription differences**, like those of the report: the ebook differs
  from the 1910 print, and no published erratum covers the difference.

[`changes.diff`](changes.diff) has the 39 lines they change. It applies on top of the corrected file that was sent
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

The scan of the 1910 print is the one the report names. For all 41 entries the second edition was read in two scans:
one of a copy whose title page is dated 1925 ([Internet Archive](https://archive.org/details/dli.ernet.247278)) and
one of the 1963 impression. Both have the readings given here. Volume I is reset in that edition, so its page numbers
differ.

## Transcription differences (entries 115 to 123 and 125 to 148)

### Beside the published corrections (entries 115 to 123 and 125)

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
demonstration that cites ✱40·6, the ebook has `⊢ : α = Λ ⊃ :` and the print has `⊢ :. α = Λ . ⊃ :`.

### In ✱22 to ✱94 (entries 126 to 148)

These came up in the work on the companion
[Lean formalization](../../README.md#lean-formalization), while ✱40 to ✱43 were read against the print and while its
list of Volume I's numbered propositions was checked. Each one changes a formula, the number of a proposition, or the
number of a proposition that is cited. Claude read each line twice on the 1910 page image. The second edition agrees
with the 1910 print at all 23.

```text
126. *22·61, p. 222, images/2085.svg
\quad[\text{*22*44·58}]
\text{*22*44·58} ==> \text{*22·44·58}
(the reference; the print cites *22·44 and *22·58. *44 is not used in PM, so there is no *44·58)

127. *40·12, p. 320, images/3459.svg
\supset \vdash \colon\ldotp x\in pʻ\kappa . \supset : \alpha\in\kappa . \subset . x\in\alpha\ldotp\colon
\subset ==> \supset
(1st line of Dem.)

128. *40·18, p. 322, images/3475.svg
\equiv\colon\ldotp(\gamma)\colon\ldotp\gamma\in\kappa.\lor.y\in\lambda:\supset.x\in\gamma\colon\ldotp
.y\in\lambda ==> .\gamma\in\lambda
(Dem., the line citing *22·34)

129. *40·25, p. 324, images/3499.svg
\exists!\kappa\cap\hat{a}(x\in\alpha).&\equiv.(\exists \gamma).\gamma\in\kappa.\gamma\in\hat{a}(x \in\alpha)
\hat{a}(x\in\alpha).&\equiv.(\exists \gamma).\gamma\in\kappa.\gamma\in\hat{a} ==> \hat{\alpha}(x\in\alpha).&\equiv.(\exists \gamma).\gamma\in\kappa.\gamma\in\hat{\alpha}
(1st line of Dem., both places; the print has a Greek α under the circumflex, as in entry 47, which corrects the statement)

130. *40·25, p. 324, images/3499.svg
[\text{*20·3}] &\equiv.(\exists \gamma).\gamma\in\kappa.\gamma\in\gamma.
\gamma\in\gamma ==> x\in\gamma
(2nd line of Dem.)

131. *40·27, p. 324, images/3503.svg
\gamma\in\kappa.\supset_{\gamma}.\alpha\cap\gamma=\lor\colon\colon\supset\vdash
\lor ==> \Lambda
(last line of Dem.; the print has Λ, as in the statement)

132. *40·32, p. 324, images/3509.svg
\supset\vdash.pʻRʻʻ\alpha\cup pʻRʻʻ\beta\subset pʻ(Rʻʻ\alpha\cup Rʻʻ\beta)
(Rʻʻ\alpha\cup Rʻʻ\beta) ==> (Rʻʻ\alpha\cap Rʻʻ\beta)
(line (2) of Dem.)

133. *40·451, p. 326, images/3533.svg
\supset: y \in \beta. \supset. pCRʻʻ\beta \subset Rʻy.
pCR ==> pʻR
(1st line of Dem.)

134. *40·61, p. 327, images/3546.svg
\text{Similarly},\qquad \vdash: \text{Hp}.\,\supset. pʻ\overleftarrow{R}ʻʻ\beta \subset \overline{R}ʻʻ\beta
\overline{R} ==> \breve{R}
(line (2) of Dem.; the print has the sign for the converse)

135. *40·7, p. 329, images/3568.svg
\vdash . sʻ \alpha \unicode{x2640} ʻʻ \beta = \hat{z} \{( \exists \gamma, y )
\unicode{x2640} ==> \unicode{x2640}_{,,}
(2nd line of Dem.; the print has the two commas under ♀, as in the statement)

136. *40·71, p. 330, images/3573.svg
\unicode{x2640}ʻʻ sʻ\kappa
\unicode{x2640}ʻʻ ==> \unicode{x2640}yʻʻ
(the last member of the statement; the ebook has the y in the 1st line of Dem.)

137. *42·2, p. 338, images/3673.svg
Cʻ\dot{s}ʻCʻP=sʻCʻʻCʻP=FʻʻCʻP=\overrightarrow{F}^{2}ʻP
\overrightarrow{F}^{2} ==> \overrightarrow{F^{2}}
(the arrow of the print reaches over the 2: it belongs to the square of F. With the arrow over F alone, the ebook has the square of the relation F with an arrow)

138. Paragraph after *42·2, p. 338, images/3679.svg
members of \(CʻP\), and \(\overrightarrow{F}^{2}ʻP\) is all members of
\overrightarrow{F}^{2} ==> \overrightarrow{F^{2}}
(the same)

139. *42·2, p. 338, images/3680.svg
& =\overrightarrow{F}^{2}ʻP &\qquad \text{(3)}
\overrightarrow{F}^{2} ==> \overrightarrow{F^{2}}
(the same, line (3) of Dem.)

140. *42·21, p. 339, images/3681.svg
=CʻʻFʻʻCʻP=Cʻʻ\overrightarrow{F}^{2}ʻP
\overrightarrow{F}^{2} ==> \overrightarrow{F^{2}}
(the same)

141. *42·22, p. 339, images/3683.svg
&=FʻʻFʻʻCʻP=Fʻʻ\overrightarrow{F}^{2}ʻP=\overrightarrow{F}^{3}ʻP
\overrightarrow{F}^{2}ʻP=\overrightarrow{F}^{3} ==> \overrightarrow{F^{2}}ʻP=\overrightarrow{F^{3}}
(the same, with the 2 and with the 3)

142. *51·231, p. 359, images/3924.svg
[\text{*3·191}]
*3·191 ==> *13·191
(Dem.; the ebook has no *3·191)

143. *52·23, p. 365, images/4005.svg
\vdash.\text{*52·21.*2·35}.&\supset\vdash.\Lambda\in - 1.
*2·35 ==> *22·35
(Dem.; the ebook has no *2·35)

144. *56·113 in the Summary of *56, p. 395, images/4342.svg
<b>*56·113.</b> \(\vdash.\dot{2}-2_{r}=\hat{R}\{(\exists a).R=a\downarrow a\}\)</p>
\dot{2}-2_{r}=\hat{R}\{(\exists a).R=a\downarrow a\} ==> 2_{r}=\dot{2}\cap \breve{C}ʻʻ2
(the ebook gives *56·113 the statement of *56·13, which comes next in the Summary, and uses its image. The statement of *56·113 is right on p. 397, images/4363.svg. The context line starts before the formula, at the bold proposition number)

145. *73·701, p. 486, images/5585.svg
\vdash.\text{*73·030}.&\supset\vdash:\text{Hp}.\supset.
*73·030 ==> *73·03
(1st line of Dem.)

146. *93·12, p. 610, HTML text, just before images/7027.svg
<b><a id="*93·12">*92·12</a>.</b>
>*92·12< ==> >*93·12<
(this corrects the bold proposition number, not the image. The number in the link target is right. *92·12 is another proposition, on p. 602)

147. *93·2, p. 611, HTML text, just before images/7033.svg
<b><a id="*93·2">*92·2</a>.</b>
>*92·2< ==> >*93·2<
(the same; there is no *92·2)

148. *94·63, p. 625, images/7180.svg
\vdash. \text{*91·5020}. &\supset\vdash . R\mid S \unicode{x2abd}
*91·5020 ==> *91·502
(1st line of Dem.)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 126 | p. 222 (DjVu page 244) | p. 210 |
| 127 | p. 320 (DjVu page 342) | p. 305 |
| 128 | p. 322 (DjVu page 344) | p. 307 |
| 129, 130 | p. 324 (DjVu page 346) | p. 308 |
| 131, 132 | p. 324 (DjVu page 346) | p. 309 |
| 133 | p. 326 (DjVu page 348) | p. 311 |
| 134 | p. 327 (DjVu page 349) | p. 312 |
| 135 | p. 329 (DjVu page 351) | p. 313 |
| 136 | p. 330 (DjVu page 352) | p. 314 |
| 137 to 139 | p. 338 (DjVu page 360) | p. 322 |
| 140, 141 | p. 339 (DjVu page 361) | p. 322 |
| 142 | p. 359 (DjVu page 381) | p. 343 |
| 143 | p. 365 (DjVu page 387) | p. 349 |
| 144 | p. 395 (DjVu page 417) | p. 377 |
| 145 | p. 486 (DjVu page 508) | p. 464 |
| 146 | p. 610 (DjVu page 632) | p. 582 |
| 147 | p. 611 (DjVu page 633) | p. 582 |
| 148 | p. 625 (DjVu page 647) | p. 595 |

12 of these 23 places (entries 126 to 128, 130 to 133, 142, 143 and 145 to 147) are also among the 215 body rows
counted in [docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050), so they do not add to that
count. The human check took a sample of those rows, some of these places among them, and publishes no individual
answers for these places, so every entry here is awaiting human check until it has been checked as an entry.

### Known and not entries here

- **✱40·24 and the statement of ✱40·61.** Entry 134 corrects the bar over R in the demonstration of ✱40·61, and the
  statement has the same bar. In ✱40·24 Claude reads an s in the last member that the ebook does not have. ✱40·24 is
  draft entry 48 and the statement of ✱40·61 is draft entry 55. The human check could confirm
  [neither of them](../vol1.md#3-not-in-the-revised-or-final-report-6-entries), so they are held there and are not
  repeated here.
- **✱94·63, line (1).** The ebook has nothing between R and S with the subscript "po", where the second edition has
  the sign | for the relative product. In the scan of the 1910 print there is only a faint trace of that sign.
- **Dots, other punctuation and type.** Differences of these kinds in the same lines and demonstrations are not
  entries. For example, in the line of entry 129 the print has a dot after the reference to ✱22·33.

The propositions named on this page were not compared with the print line by line, so there may be others.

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
From the root of this repository, this writes a copy with all 148 entries applied:

```sh
patch -o 78050-src-with-additions.htm errata/vol1-corrected-source/78050-src.htm errata/vol1-additions/changes.diff
```

[`scripts/apply_report_to_source.py`](../../scripts/apply_report_to_source.py), run with `--with-additions` on
Project Gutenberg's original 78050-src.htm, gives the same 2,349,403 bytes, with sha256
`34f2c49885d76f40ca5e852b68d7cc9ac79c4f0ea72bee3ca8914a28f12426e1`. That copy is not kept in this repository. None of
the 39 lines is among the 107 the report changes, so the two sets can be applied in either order.
