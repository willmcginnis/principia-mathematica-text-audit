# Volume I: 327 entries added after the report

**The list is not complete** ([how much of the volume was read](#how-much-of-volume-i-was-read)).

**These 327 entries have not been sent to Project Gutenberg. As entries, all of them are
["awaiting human check"](../../docs/GLOSSARY.md).** Project
Gutenberg received the [107-entry report](../vol1.md#2-the-final-report-107-entries), the
[corrected source file](../vol1-corrected-source/README.md) and the
[diff against the original](../vol1-source-changes.diff). None of them includes these 327 changes.

The entries continue the report's numbering, 108 to 434, and use its format: a context line that occurs exactly once
in 78050-src.htm, then "old ==> new", the change to make inside that line. Claude put them together and read each
one on the page images. They are of two kinds:

- **8 entries (108 to 114 and 124) are Whitehead and Russell's own published corrections**, which the ebook lacks or
  has only in part. They come from 7 published errata; entries 110 and 111 belong to the same one.
- **319 entries (115 to 123 and 125 to 434) are transcription differences**, like those of the report: the ebook differs
  from the 1910 print, and no published erratum covers the difference.

[`changes.diff`](changes.diff) has the 324 lines they change. It applies on top of the corrected file that was sent
([below](#applying-them)).

## How much of Volume I was read

- **In full, beside the ebook's source:** p. 197, pp. 369 to 375 and pp. 378 to 518 of the 1910 print. Claude read them
  whole, once. It is one reading by one AI model, so small differences may be left there too.
- On the other pages the full-page pass used machine readings, with the gaps described in
  [METHODOLOGY §2](../../METHODOLOGY.md#2-blind-reading). Claude also compared selected passages with the ebook's source. ✱40 to
  ✱43 and ✱50 to ✱52 were also read in the print for the Lean formalization, but no full comparison with the ebook's
  source is recorded for them. More differences are to be expected on all these pages.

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

The scan of the 1910 print is the one the report names. For all 327 entries the second edition was read in two scans:
one of a copy whose title page is dated 1925 ([Internet Archive](https://archive.org/details/dli.ernet.247278)) and
one of the 1963 impression. Both have the readings given here, except that at entry 214 both have round brackets, not
curly ones. Volume I is reset in that edition, so its page numbers differ.

## Transcription differences (entries 115 to 123 and 125 to 434)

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
counted in [docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050), and one (entry 144) is among
the 47 tier-2 rows counted there, so they do not add to those counts. The human check took a sample of the body rows,
some of these places among them, and publishes no individual answers for these places, so every entry here is awaiting
human check until it has been checked as an entry.

### In ✱50 to ✱52 (entries 149 to 170)

These came up in the work on the Lean formalization, while ✱50 to ✱52 were read in the print for it. Each one changes
a formula or the number of a proposition that is cited, or takes a stray bracket or star out of a reference. Claude
read each line twice on the 1910 page image. The second edition agrees with the 1910 print at all 22.

```text
149. *50·63 in the Summary of *50, p. 349, images/3783.svg
\vdash:\text{D}ʻR\subset \alpha.\subset.I\upharpoonright\alpha \mid R=R
\alpha.\subset.I ==> \alpha.\supset.I
(the statement is right on p. 355)

150. *50·15, p. 350, images/3800.svg
\vdash.(y).\exists!Iʻy \quad[\text{*50·14.*14·21.*10·11}]
\exists! ==> \text{E}!
(the print has E!, which PM uses of a description; ∃! is used of a class)

151. *50·24, p. 351, images/3812.svg
\equiv :(x)=.{\sim}(xRx)\colon\ldotp\supset\vdash.\text{Prop}
(x)=. ==> (x).
(last line of Dem.; the print has no equals sign)

152. *50·43, p. 353, images/3830.svg
R\dot{\cap})\breve{R} = \dot{\Lambda}
\dot{\cap})\breve ==> \dot{\cap}\breve
(the print has no bracket here)

153. *50·5, p. 353, images/3839.svg
[\text{*35·11}] & \equiv \alpha\upharpoonleft I\upharpoonright \alpha
\equiv ==> =
(line (2) of Dem.)

154. *51·59 in the Summary of *51, p. 357, images/3891.svg
\vdash:\psi{\breve{\iota}ʻ\hat{z}(\phi z)}.\equiv.\psi(℩x)(\phi x)
\psi{\breve{\iota}ʻ\hat{z}(\phi z)} ==> \psi\{\breve{\iota}ʻ\hat{z}(\phi z)\}
(the print has curly brackets here; unescaped, they do not show)

155. *51·2, p. 358, images/3907.svg
\equiv:\iotaʻ x\supset \alpha\colon\ldotp\supset\vdash.\text{Prop}
x\supset \alpha ==> x\subset \alpha
(last line of Dem.; entry 58 corrects the statement)

156. *51·21, p. 358, images/3913.svg
\vdash.\text{*22·33·5}.\supset\vdash:x\in\alpha
*22·33·5 ==> *22·33·35
(1st line of Dem.; the print cites *22·33 and *22·35)

157. *51·22, p. 358, images/3917.svg
\equiv.\iotaʻ x\supset \beta.\alpha=\beta - \iotaʻ x.
x\supset \beta ==> x\subset \beta
(Dem., the line after the one that cites *24·47)

158. *51·236, p. 359, images/3932.svg
\equiv:z=x.\lor.z\in\beta \quad[(\text{*22·34.*51·15}]
[(\text ==> [\text
(the reference; the print has no round bracket)

159. *51·237, p. 359, images/3933.svg
&[(\text{*51·236.*10·11.*20·18}]
[(\text ==> [\text
(the same)

160. *51·24, p. 360, images/3939.svg
\vdash\colon\colon \iotaʻ y\supset \iotaʻ x\cup \beta.
y\supset \iotaʻ ==> y\subset \iotaʻ
(Dem., the line after the one that cites *51·236; the ebook has the statement right)

161. *51·55, p. 362, images/3966.svg
\text{E}\breve{\iota}ʻ\alpha.&\equiv:(\exists x):y\in\alpha.\equiv_{y}.y=x:
\text{E}\breve ==> \text{E}!\breve
(1st line of Dem.)

162. *51·59, p. 362, images/3972.svg
\vdash:\psi{\breve{\iota}ʻ\hat{z}(\phi z)}.\equiv.\psi({℩}x)(\phi x)
\psi{\breve{\iota}ʻ\hat{z}(\phi z)} ==> \psi\{\breve{\iota}ʻ\hat{z}(\phi z)\}
(as entry 154)

163. *52·01, p. 364, images/3982.svg
<b>*52·01</b> \(\hat{\alpha }
\(\hat ==> \(1 = \hat
(the definition of 1; the ebook leaves out "1 =". The context line starts before the formula, at the bold proposition number)

164. *52·173, p. 364, images/3995.svg
\quad[\text{*51·53.*52·5}]
*52·5 ==> *52·15
(the reference; there is no *52·5)

165. *52·21, p. 365, images/4002.svg
\supset\vdash:\lambda{\sim}\in\text{1}
\lambda ==> \Lambda
(last line of Dem.; the print has Λ, as in the statement)

166. *52·31, p. 365, images/4010.svg
\vdash.\text{*52·14}.\supset\vdash:\kappa\supset\text{1}.
\kappa\supset ==> \kappa\subset
(1st line of Dem.; entry 63 corrects the statement)

167. *52·4, p. 365, images/4012.svg
\vdash.\text{2*4·51.*10·53.*11·62}.
2*4·51 ==> *24·51
(line (2) of Dem.)

168. *52·4, p. 365, images/4012.svg
\supset\colon\colon \alpha\in\text{1}.\lor.\alpha=\Lambda:\equiv\colon\ldotp x,y\in\alpha
\supset\colon\colon ==> \supset\vdash\colon\colon
(line (3) of Dem.; the print has ⊢ after the first ⊃)

169. *52·46, p. 366, images/4024.svg
\vdash.\text{*(2).*11·11·35.*52·1}.
*(2) ==> (2)
(line (3) of Dem.; the reference is to line (2) of the same demonstration, not to a proposition)

170. *52·46, p. 366, images/4024.svg
\vdash.\text{*(3).*52·44}.
*(3) ==> (3)
(last line of Dem.; the same, with line (3))
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 149 | p. 349 (DjVu page 371) | p. 333 |
| 150 | p. 350 (DjVu page 372) | p. 334 |
| 151 | p. 351 (DjVu page 373) | p. 335 |
| 152 | p. 353 (DjVu page 375) | p. 336 |
| 153 | p. 353 (DjVu page 375) | p. 337 |
| 154 | p. 357 (DjVu page 379) | p. 341 |
| 155 to 157 | p. 358 (DjVu page 380) | p. 342 |
| 158, 159 | p. 359 (DjVu page 381) | p. 343 |
| 160 | p. 360 (DjVu page 382) | p. 344 |
| 161, 162 | p. 362 (DjVu page 384) | p. 346 |
| 163 | p. 364 (DjVu page 386) | p. 347 |
| 164 | p. 364 (DjVu page 386) | p. 348 |
| 165 | p. 365 (DjVu page 387) | p. 348 |
| 166 to 168 | p. 365 (DjVu page 387) | p. 349 |
| 169, 170 | p. 366 (DjVu page 388) | p. 350 |

15 of these 22 places (entries 150 to 153, 155 to 160, 164, 165 and 168 to 170) are also among the 215 body rows, and
two (entries 152 and 163) are among the 47 tier-2 rows that [docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050)
counts under "Further candidates", so they do not add to those counts. The human check's sample included some of these
places too; no individual answers are published for them. As entries, all 22 are awaiting human check.

### In ✱53 and ✱54, and at two earlier places (entries 171 to 193)

Entries 173 to 193 came up in the work on the Lean formalization, while ✱53 and ✱54 were read in the print for it.
Entry 171, at ✱20·01, is one of the 215 body rows named below, and entry 172, at ✱40·02, came up when the entries
before it were checked. Each one changes a formula or the number of a proposition that is cited, or puts right a stray
or missing bracket or star. Claude read each line twice on the 1910 page image. The second edition agrees with the 1910
print at all 23.

```text
171. Displayed line after *20·01, p. 197, images/1759.svg
\exists!(℩x)(\psi x)\,\, \text{is}\,\, (\exists \phi):\phi!x.\equiv_{x}.\psi x,
\exists!(℩x) ==> \text{E}!(℩x)
(the print has E!, which PM uses of a description, as at entry 150)

172. *40·02, p. 320, images/3455.svg
sʻ\kappa = \hat{x} {(\exists\alpha) . \alpha\in\kappa . x\in\alpha} \quad\text{Df}\)
{(\exists\alpha) . \alpha\in\kappa . x\in\alpha} ==> \{(\exists\alpha) . \alpha\in\kappa . x\in\alpha\}
(the definition of sʻκ; the print has curly brackets here; unescaped, they do not show)

173. *53·02, p. 369, images/4054.svg
\equiv.(\exists \beta=\alpha.x\in\beta.\\
(\exists \beta=\alpha ==> (\exists \beta).\beta=\alpha
(2nd line of Dem.)

174. Remark after *53·12, p. 369, images/3412.svg
<p>This proposition shows the connection between the product \(pʻ\kappa\)
\(pʻ\kappa\) ==> \(\dot{p}ʻ\kappa\)
(the print has a dot over p, for the product of a class of relations. The ebook uses the same image on this page for the pʻκ of the remark after *53·1, which is right, so the image itself must not be changed)

175. *53·16, p. 370, images/4068.svg
\dot{p}ʻ (\lambda\cup \iotaʻ R)=\dot{p}ʻ \lambda\dot{cap}R
\dot{cap} ==> \dot{\cap}
(the ebook shows the letters "cap" for the sign)

176. *53·222, p. 371, images/4081.svg
\supset.\breve{\iota}ʻʻ\kappa&=\breve{\iota}ʻʻ\iota ʻ\alpha\\
\iota ʻ\alpha ==> \iotaʻʻ\alpha
(1st line of Dem.; the print has the double inverted comma here too, as in the hypothesis)

177. *53·231, p. 371, images/4085.svg
\supset\colon x\in\alpha\supset{x}.x&=y\colon\ldotp\\
\alpha\supset{x}. ==> \alpha.\supset_{x}.
(2nd line of Dem.; the print has x as a subscript of ⊃, and a dot before ⊃)

178. *53·33, p. 372, images/4099.svg
\quad\left[\text{*53*31}\, \frac{s}{R}\right]\)</p>
*53*31 ==> *53·31
(the reference)

179. *53·34, p. 372, images/4100.svg
\quad\left[\text{*53*32}\, \frac{s}{R}\right]\)</p>
*53*32 ==> *53·32
(the reference)

180. *53·35, p. 372, images/4102.svg
[\text{*53·11}] &= sʻ \kappa \cup \iotaʻ \lambda\\
\iotaʻ \lambda ==> sʻ \lambda
(2nd line of Dem.)

181. Paragraph before *53·6, p. 373, HTML text, just before images/4114.svg
(\(\overrightarrow{R}ʻʻ\text{V}\) are both important classes.</p>
(\(\overrightarrow ==> \(\overrightarrow
(the print has no bracket here; the ebook opens one and does not close it. The image is right)

182. *53·6, p. 373, images/4115.svg
\overrightarrow{R}ʻʻ \alpha=\iotaʻ\Lambda.\overrightarrow{R}ʻʻ \alpha=\iotaʻ\Lambda\)</p>
\Lambda.\overrightarrow{R} ==> \Lambda.\overleftarrow{R}
(the last member of the statement; the ebook has the left arrow in line (3) of Dem.)

183. *53·6, p. 373, images/4116.svg
\vdash.\text{*33·15·241.24·13}.\supset
241.24·13 ==> 241.*24·13
(line (1) of Dem., the star before 24·13)

184. *53·6, p. 373, images/4116.svg
\overrightarrow{R}ʻʻ\alpha&=\hat{\beta}\{\exists x).x\in\alpha.\beta=\Lambda\}\\
\{\exists x) ==> \{(\exists x)
(2nd line of Dem.)

185. *54·411, p. 378, images/4163.svg
\quad[\text{*54·41·02}]\)</p>
*54·41·02 ==> *54·41·102
(the reference; the print cites *54·41 and *54·102)

186. *54·42, p. 379, images/4165.svg
\lor.\beta = \iotaʻy.\iota.\beta = \alpha:\exists!\beta:\\
.\iota.\beta ==> .\lor.\beta
(2nd line of Dem.)

187. *54·5, p. 380, images/4179.svg
\supset:\alpha=\lambda.\lor.\alpha=\iotaʻ z.\lor.\alpha=\iotaʻ w.
\lambda ==> \Lambda
(line (1) of Dem.)

188. *54·55, p. 381, images/4191.svg
\hat{\alpha}{x,y\in\alpha.x\neq y.\supset_{x,y}.\alpha=\iotaʻ x\cup \iotaʻ y}\)</p>
{x,y\in\alpha.x\neq y.\supset_{x,y}.\alpha=\iotaʻ x\cup \iotaʻ y} ==> \{x,y\in\alpha.x\neq y.\supset_{x,y}.\alpha=\iotaʻ x\cup \iotaʻ y\}
(the print has curly brackets here; unescaped, they do not show)

189. *54·6, p. 382, images/4195.svg
\Lambda.x,xʻ\in\alpha.y,yʻ\in\beta.\supset:
x,xʻ\in\alpha.y,yʻ\in ==> x,x'\in\alpha.y,y'\in
(the statement, 1st line. The print has the accents of x' and y'. The ebook has the inverted comma that PM writes after a function, as in ιʻx. It has x' right in two lines of Dem.)

190. *54·6, p. 382, images/4195.svg
\iotaʻ x\cup \iotaʻ y=\iotaʻ xʻ\cup \iotaʻ yʻ.\equiv.x=xʻ.y=yʻ\)</p>
xʻ\cup \iotaʻ yʻ.\equiv.x=xʻ.y=yʻ ==> x'\cup \iotaʻ y'.\equiv.x=x'.y=y'
(the same, 2nd line)

191. *54·6, p. 382, images/4196.svg
\iotaʻ y\subset \beta.\iotaʻ yʻ\subset \beta.\alpha\cap \beta=\Lambda:\\
yʻ\subset ==> y'\subset
(the same, 1st line of Dem.)

192. *54·6, p. 382, images/4196.svg
\iotaʻ y=\iotaʻ xʻ\cup \iotaʻ yʻ.&\equiv.\iotaʻ x=\iotaʻ xʻ.\iotaʻ y=\iotaʻ yʻ.\\
xʻ\cup \iotaʻ yʻ.&\equiv.\iotaʻ x=\iotaʻ xʻ.\iotaʻ y=\iotaʻ yʻ. ==> x'\cup \iotaʻ y'.&\equiv.\iotaʻ x=\iotaʻ x'.\iotaʻ y=\iotaʻ y'.
(the same, 2nd line of Dem.)

193. *54·6, p. 382, images/4196.svg
\equiv.x=x'.y=yʻ\colon\ldotp\supset\vdash.\text{Prop} \\
y=yʻ ==> y=y'
(the same, 3rd line of Dem.)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 171 | p. 197 (DjVu page 219) | p. 188 |
| 172 | p. 320 (DjVu page 342) | p. 305 |
| 173, 174 | p. 369 (DjVu page 391) | p. 353 |
| 175 | p. 370 (DjVu page 392) | p. 353 |
| 176 | p. 371 (DjVu page 393) | p. 354 |
| 177 | p. 371 (DjVu page 393) | p. 355 |
| 178 to 180 | p. 372 (DjVu page 394) | p. 356 |
| 181 to 184 | p. 373 (DjVu page 395) | p. 357 |
| 185 | p. 378 (DjVu page 400) | p. 361 |
| 186 | p. 379 (DjVu page 401) | p. 362 |
| 187 | p. 380 (DjVu page 402) | p. 363 |
| 188 | p. 381 (DjVu page 403) | p. 364 |
| 189 to 193 | p. 382 (DjVu page 404) | p. 365 |

8 of these 23 places (entries 171, 173, 174, 178, 181 and 185 to 187) are also among the 215 body rows, and two
(entries 175 and 182) are among the 47 tier-2 rows, so they do not add to those counts in
[docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). The dot that entry 177 puts in is one of
the 74 dot-only rows there. None of the 23 was in the human check, and all are awaiting human check.

### In ✱55, and on pp. 197, 198 and 222 (entries 194 to 222)

Entries 201 to 219 came up in the work on the Lean formalization, while ✱55 was read in the print for it. Entries 194
to 199 and 220 to 222, on pp. 197 and 198, were first found by a program that compared the ebook with machine readings
of the page images, and entry 200, at ✱22·59, is one of the 215 body rows named below. Each one changes a formula or
the number of a proposition that is cited, or puts right a stray or missing bracket, star or other character. Claude
read each line twice on the 1910 page image. The second edition agrees with the 1910 print at all of them but one: at
entry 214 it has round brackets, where the 1910 print has curly ones.

```text
194. Paragraph after *20·01, p. 197, images/1528.svg
\(\phi!\hat{z}\), which is defined whenever
\phi!\hat{z} ==> \psi\hat{z}
(the 1st sentence, "Here ... is in reality a function of". The print has the letter ψ, and no "!". This image also serves the φ!ẑ of the sentences before, which is right, so the image itself must not be changed)

195. Paragraph after *20·01, p. 197, images/611.svg
determined by the function \(\psi!\hat{z}\)."
\psi!\hat{z} ==> \psi\hat{z}
(the print has no "!" here. This image, too, serves other places in the ebook, so it must not be changed itself)

196. Paragraph after *20·01, p. 197, images/611.svg
function of \(\psi!\hat{z}\), and that, applying
\psi!\hat{z} ==> \psi\hat{z}
(the same)

197. Paragraph after *20·01, p. 197, images/611.svg
\(\psi!\hat{z}\).</p>
\psi!\hat{z} ==> \psi\hat{z}
(the same, at the end of the paragraph)

198. Paragraph before *20·02, p. 197, images/611.svg
\(\psi!\hat{z}\)." We therefore introduce
\psi!\hat{z} ==> \psi\hat{z}
(the same)

199. Last paragraph on the page, after *20·02, p. 197, images/1765.svg
or \(\hat{z}!(\phi z)\). When a small Greek letter occurs
\hat{z}!(\phi z) ==> \hat{z}(\phi!z)
(the print has the "!" after φ)

200. *22·59, p. 222, images/2080.svg
[\text{*10*22}]
*10*22 ==> *10·22
(the reference in the 2nd line of Dem.)

201. Summary of *55, 1st paragraph, p. 383, images/4197.svg
they hold for \(\iotaʻ x\downarrow \iotaʻ x\) as well as
x\downarrow \iotaʻ x ==> x\uparrow \iotaʻ x
(the print has the arrow pointing up)

202. Summary of *55, 1st paragraph, p. 383, images/4198.svg
for \(\iotaʻ x\uparrow \iotaʻ x\) (where \(x\neq y\)); on the other
\iotaʻ x\) (where ==> \iotaʻ y\) (where
(the print has ιʻy after the arrow)

203. Summary of *55, 2nd paragraph, p. 383, images/4198.svg
<p>The notation \(\iotaʻ x\uparrow \iotaʻ x\) is cumbrous, and does not
\iotaʻ x\) is ==> \iotaʻ y\) is
(the same)

204. Summary of *55, p. 384, images/4200.svg
Similar remarks apply to the relation \(x\downarrow\). The class
x\downarrow ==> \downarrow x
(the print has the arrow before x. This image also serves the x↓ of the sentences before, which is right, so the image itself must not be changed)

205. Summary of *55, p. 384, images/4214.svg
\(x\downarrowʻʻ\alpha\), consisting of all couples whose referent is a
x\downarrowʻʻ\alpha ==> \downarrow xʻʻ\alpha
(the print has the arrow before x here too, in the next line of the source)

206. *55·5 (Summary), p. 384, images/4218.svg
\unicode{x2abd}x\downarrow y\unicode{x228d}z w.\equiv:\\
z w ==> z\downarrow w
(the ebook has this arrow in *55·5 itself, on p. 391)

207. Summary of *55, paragraph after *55·54, p. 384, images/4220.svg
field are the two corresponding ordinal couples \(x\downarrow)y\)
\downarrow)y ==> \downarrow y
(the print has no bracket here. The ebook puts this paragraph after its marker for p. 385)

208. Summary of *55, paragraph after *55·54, p. 384, images/4223.svg
\(R\mid(x\downarrow y)\), \(x\downarrow y)\mid S\), and
\(x\downarrow y)\mid ==> \((x\downarrow y)\mid
(the same paragraph; the print has the opening bracket too)

209. *55·22, p. 386, images/4249.svg
\vdash.\text{D}ʻx\downarrow =\breve{R}\{(\exists y).R=x\downarrow y\}
\breve{R} ==> \hat{R}
(the print has a circumflex over R. Entry 69 of the report makes the same change in *55·221)

210. *55·23, p. 387, images/4256.svg
\hat{R}{(\exists y).y\in\alpha.R=x\downarrow y}
{(\exists y).y\in\alpha.R=x\downarrow y} ==> \{(\exists y).y\in\alpha.R=x\downarrow y\}
(the print has curly brackets here; unescaped, they do not show)

211. *55·231, p. 387, images/4257.svg
\hat{R}{(\exists y).y\in\alpha.R=y\downarrow x}
{(\exists y).y\in\alpha.R=y\downarrow x} ==> \{(\exists y).y\in\alpha.R=y\downarrow x\}
(the same)

212. *55·3, p. 388, images/4278.svg
\dot{\exists}!(x\downarrow y)\unicode{x228d} R
\unicode{x228d} R ==> \dot{\cap}R
(the print has ∩ with a dot. The ebook has it in the Summary, on p. 384)

213. *55·341, p. 389, images/4286.svg
\vdash.\text{*4·42}.\supset\colon\ldotp R\unicode{x2abd}x
\supset\colon ==> \supset\vdash\colon
(1st line of Dem.; the print has ⊢ after the first ⊃)

214. *55·36, p. 389, images/4290.svg
&\equiv.{R\dot{-}x\downarrow y}\unicode{x228d}x\downarrow y=R:
{R\dot{-}x\downarrow y} ==> \{R\dot{-}x\downarrow y\}
(last line of Dem.; the print has curly brackets here; unescaped, they do not show. The second edition has round brackets)

215. *55·4, p. 389, images/4293.svg
a{x\downarrow y\unicode{x228d}z\downarrow w}b
{x\downarrow y\unicode{x228d}z\downarrow w} ==> \{x\downarrow y\unicode{x228d}z\downarrow w\}
(the print has curly brackets here; unescaped, they do not show)

216. *55·53, p. 392, images/4311.svg
\vdash.\text{(1).(2).&(3).(4).(5)}.
(2).&(3) ==> (2).(3)
(the line of Dem. after line (5); the ebook shows a stray "&")

217. *55·53, p. 392, images/4311.svg
\cup \iotaʻ y .\cup . R\unicode{x2abd}(\iotaʻ
.\cup . ==> .\supset .
(the line of Dem. that cites *35·91)

218. *55·621, p. 394, images/4332.svg
&[\text{Proof as in *55·6}]\end{align}\]</p>
*55·6} ==> *55·62}
(the reference)

219. *55·632, p. 394, images/4337.svg
&\supset.x{(P\Arrowvert Q)ʻ (y\downarrow z)}w
{(P\Arrowvert Q)ʻ (y\downarrow z)} ==> \{(P\Arrowvert Q)ʻ (y\downarrow z)\}
(line (1) of Dem.; the print has curly brackets here; unescaped, they do not show)

220. First paragraph on the page, before *20·03, p. 198, images/1766.svg and images/1767.svg
as \(\hat{z}(\phi!z)\) or \(\hat{z}!(\phi!z)\) is practically almost
\hat{z}(\phi!z)\) or \(\hat{z}!(\phi!z) ==> \hat{z}(\phi z)\) or \(\hat{z}(\phi!z)
(both formulas: the first has no "!" in the print, and the second has it only after φ. The first image also serves other places in the ebook, such as the ẑ(φ!z) of the sentence before, which is right, so the image itself must not be changed)

221. Paragraph after *20·03, p. 198, images/1770.svg
\hat{\alpha}\{(\exists\phi).\alpha=\hat{z}!(\phi!z)\}\)" has
\hat{z}!( ==> \hat{z}(
(the print has the "!" only after φ. This is the expression that *20·03 defines Cls by; entry 14 of the report makes the same change in *20·03 itself)

222. Paragraph after *20·03, p. 198, images/1770.svg
\hat{\alpha}\{(\exists\phi).\alpha=\hat{z}!(\phi!z)\}\)," wherever
\hat{z}!( ==> \hat{z}(
(the same, in the next sentence)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 194 to 199 | p. 197 (DjVu page 219) | p. 188 |
| 200 | p. 222 (DjVu page 244) | p. 209 |
| 201 to 203 | p. 383 (DjVu page 405) | p. 366 |
| 204 to 208 | p. 384 (DjVu page 406) | p. 367 |
| 209 | p. 386 (DjVu page 408) | p. 369 |
| 210, 211 | p. 387 (DjVu page 409) | p. 370 |
| 212 | p. 388 (DjVu page 410) | p. 371 |
| 213 to 215 | p. 389 (DjVu page 411) | p. 372 |
| 216, 217 | p. 392 (DjVu page 414) | p. 374 |
| 218, 219 | p. 394 (DjVu page 416) | p. 376 |
| 220 to 222 | p. 198 (DjVu page 220) | p. 188 |

4 of these 29 places (entries 200, 203, 217 and 218) are also among the 215 body rows, and one (entry 206) is among
the 47 tier-2 rows, so they do not add to those counts in
[docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). None of the 29 was in the human check, and
all are awaiting human check. Three more places in ✱55 where the ebook differs, in ✱55·11, ✱55·121 and ✱55·221, are
entries 67 to 69 of [the report](../vol1.md#2-the-final-report-107-entries).

### In ✱56, ✱60 and ✱61 (entries 223 to 231)

These came up in the work on the Lean formalization, while ✱56, ✱60 and ✱61 were read in the print for it. The
exception is entry 224, in the Summary of ✱60, which was first found by the program that found entries 194 to 199 and
220 to 222. At entries 226 and 230 the ebook repeats the statement of another proposition. The others change a sign, brackets, a star
or the number of a proposition that is cited. Claude read each line twice on the 1910 page image. The second edition
agrees with the 1910 print at all nine.

```text
223. *56·191, p. 399, images/4386.svg
&[\text{Proof as in *56*19}]\end{align}\]</p>
*56*19 ==> *56·19
(the reference)

224. *60·01 in the Summary of *60, p. 406, images/4446.svg
\hat{\alpha}{\kappa=\hat{\beta}(\beta\subset\alpha)}
{\kappa=\hat{\beta}(\beta\subset\alpha)} ==> \{\kappa=\hat{\beta}(\beta\subset\alpha)\}
(the print has curly brackets here; unescaped, they do not show. The ebook has them in *60·01 itself, on p. 407)

225. *60·15, p. 407, images/4471.svg
\vdash.\exists !\text{Cl ex}ʻ \alpha
\exists ! ==> \text{E}!
(the print has E!, which PM uses of a description, as at entry 150. Entry 70 of the report makes the same change in *60·14)

226. *60·38, p. 408, images/4493.svg
<b>*60·38.</b> \(\vdash:\alpha\in 1.\supset.\text{Cl}ʻ \alpha\subset 0\cup 1\)</p>
\supset.\text{Cl}ʻ \alpha\subset 0\cup 1 ==> \equiv.\text{Cl ex}ʻ\alpha=\iotaʻ \alpha
(the ebook gives *60·38 the statement of *60·371, which stands just before it. The context line starts before the formula, at the bold proposition number)

227. *60·38, p. 408, images/4494.svg
\exists !\iotaʻ x.\exists.\iotaʻ x=\alpha:\\
\exists. ==> \equiv.
(the line of Dem. that cites *60·21 and *10·1)

228. *60·45, p. 409, images/4503.svg
\vdash.\text{*60·2.*2·621·68}.\supset\\
*2·621·68 ==> *22·621·68
(1st line of Dem.; the print cites *22·621 and *22·68)

229. *60·5, p. 409, images/4504.svg
\vdash.\text{*40·1.*60·2}.\supset\vdash:x\in sʻ
*40·1. ==> *40·11.
(1st line of Dem.; the ebook has *40·11 at the same step of *60·501)

230. *61·31, p. 412, images/4539.svg
<b>*61·31.</b> \(\vdash.\dot{\Lambda}\in\text{Rl}ʻ P\)</p>
\dot{\Lambda}\in ==> \exists !
(the ebook gives *61·31 the statement of *61·3, which stands just before it, and uses its image, so the image itself must not be changed. The context line starts before the formula, at the bold proposition number)

231. *61·391, p. 413, images/4554.svg
\vdash:P,Q\in 2.\supset.\text{Rl}ʻ (P
\in 2. ==> \in \dot{2}.
(the print has a dot over the 2, as in *61·371, *61·372 and *61·38)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 223 | p. 399 (DjVu page 421) | p. 381 |
| 224 | p. 406 (DjVu page 428) | p. 388 |
| 225 | p. 407 (DjVu page 429) | p. 389 |
| 226, 227 | p. 408 (DjVu page 430) | p. 390 |
| 228, 229 | p. 409 (DjVu page 431) | p. 391 |
| 230 | p. 412 (DjVu page 434) | p. 393 |
| 231 | p. 413 (DjVu page 435) | p. 394 |

5 of these 9 places (entries 223 and 227 to 230) are also among the 215 body rows, and three (entries 225, 226 and 230)
are among the 47 tier-2 rows, so they do not add to those counts in
[docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). The place of entry 231, ✱61·391, is named
there too: it is one of four where a crop check of 83 other rows picked the print. The human check's sample included one
of the 9 places; no individual answer is published for it. As entries, all 9 are awaiting human check. Three more
places in ✱60 and ✱61 where the ebook differs, in ✱60·14, ✱61·14 and ✱61·15, are entries 70 to 72 of
[the report](../vol1.md#2-the-final-report-107-entries). In the Summary of ✱56, the statement of ✱56·113 is entry 144.

### In ✱24, ✱62 to ✱65 and ✱70 (entries 232 to 258)

These came up in the work on the Lean formalization. Entry 232 is on p. 239, in the remark after ✱24·52. For the
others, Claude read pp. 414 to 442 of the 1910 print in full beside the ebook's source: ✱62 to ✱65, the introduction to
the next section, and ✱70 as far as ✱70·45. Seven of the entries are in one demonstration, that of ✱70·22, where the
ebook leaves out a V nine times and twice has gs for sg. The others change a sign, a letter, brackets, or the number or
star of a proposition that is cited. Claude read each line twice on the 1910 page image. The second edition agrees with
the 1910 print at all 27. The two accents of entry 238 are faint in the scan of the 1925 copy and clear in that of the
1963 impression.

```text
232. Paragraph after *24·52, p. 239, HTML text (no image)
which depends on <a href="#*23·351">*23·351</a>, which depends on
<a href="#*23·351">*23·351</a> ==> *22·351
(the print cites *22·351, "⊢ . −α ≠ α", which *24·1 rests on. *23·351 is the analogue for relations. The ebook has no link target at *22·351, so the new reading has no link)

233. Summary of *62, 1st paragraph, p. 414, images/4572.svg
the new meaning "\(x\unicode{x03AD}\alpha\)," <i>i.e.</i>
x\unicode{x03AD}\alpha ==> x\in'\alpha
(the print has the sign of membership with an accent, for its new meaning. The ebook has the Greek letter έ)

234. Summary of *62, 1st displayed line, p. 414, images/4573.svg
&\unicode{x03AD} = \hat{x}\hat{\alpha}(x\in\alpha)
\unicode{x03AD} ==> \in'
(the same)

235. Summary of *62, 2nd displayed line, p. 414, images/4573.svg
\vdash: x\unicode{x03AD}\alpha . \equiv . x\in\alpha.
x\unicode{x03AD}\alpha ==> x\in'\alpha
(the same)

236. *62·34, p. 416, images/4613.svg
=\hat{x}{x(P\mid {\in})\beta}:\\
{x(P\mid {\in})\beta} ==> \{x(P\mid {\in})\beta\}
(Dem., the line citing *34·1; the print has curly brackets here; unescaped, they do not show)

237. *63·181, p. 423, images/4713.svg
\vdash.\text{24·6}.
24·6 ==> *24·6
(line (2) of Dem., the star before 24·6)

238. Paragraph after *64·16, p. 431, images/4843.svg
\(t_{s}^{i}ʻ\alpha\) for \(\beta\), the above
t_{s}^{i} ==> t_{s'}^{i'}
(the print has an accent on both the index and the suffix here, so that α and β may have different ones. The same image also serves "By putting ...", where the print has no accents, so the image itself must not be changed)

239. *64·23, p. 431, images/4852.svg
\vdash.tʻR=tʻ\breve{s}ʻtʻR
\breve{s} ==> \dot{s}
(the statement; the print has a dot over s, for the sum of a class of relations. The ebook has it in line (1) of Dem.)

240. *64·231, p. 431, images/4855.svg
{\sim}(\exists y).xQy:(\exists y).{\sim}(xQy)
.{\sim}(xQy) ==> .{\sim}xQy
(Dem., the line citing *5·63; the print has no brackets round xQy here)

241. *64·231, p. 431, images/4855.svg
\lor.{\sim}(\exists y).(xQy) &\qquad
(xQy) ==> xQy
(line (1) of Dem.; the same)

242. *64·32, p. 432, images/4864.svg
\equiv.\alpha\in tʻ\beta.\equiv.tʻ\alpha=ʻ\beta\end{align}
=ʻ\beta ==> =tʻ\beta
(the last member of the statement)

243. *64·33, p. 432, images/4867.svg
\vdash.\text{*64·11·313}.\supset
*64·11·313 ==> *64·311·313
(1st line of Dem.; the print cites *64·311 and *64·313)

244. Summary of *65, 1st paragraph, p. 434, images/4890.svg
Thus <i>e.g.</i> "\(\Lambda_{x}\)" will be everything
\Lambda_{x} ==> \text{V}_{x}
(the print has V, the universal class, not Λ, the null class)

245. Summary of *65, 1st paragraph, p. 434, images/34.svg
type, such as \(\Lambda\) or \(\dot{V}\), \(R_{x}\) will denote
\(\Lambda\) or ==> \(\dot{\Lambda}\) or
(the print has a dot over Λ, for the null relation. This image also serves other places in the ebook, so the image itself must not be changed)

246. Summary of *65, 1st paragraph, p. 434, images/4895.svg
\(R_{x,y}\) will denote what
R_{x,y} ==> R_{(x,y)}
(the print has round brackets in the suffix, as in *65·1, which defines this notation. The ebook uses the same image at entry 247, where the print has something else, so the two places need two images)

247. Summary of *65, 1st paragraph, p. 434, images/4895.svg
meanings for \(R(x)\) and \(R_{x,y}\). Throughout this number
R_{x,y} ==> R(x_{y})
(the print has the notation that *65·11 defines; the image is that of entry 246, used again)

248. Summary of *65, paragraph after *65·13, p. 435, images/4914.svg
\(tʻc x\cap 1\) is typically definite when
tʻc x ==> tʻx
(the print has no c)

249. *65·2, p. 436, images/4929.svg
\equiv.\alpha{\overrightarrow R\{_{(x_{y})}}\}w:\supset
{\overrightarrow R\{_{(x_{y})}}\} ==> \{\overrightarrow{R}(x_{y})\}
(last line of Dem.; the print has the opening curly bracket before R, and (x_y) on the line, as in the statement. The ebook has the bracket after R, and (x_y) as a suffix)

250. *65·3, p. 436, images/4937.svg
[\text{*65·01)}]
*65·01) ==> (*65·01)
(line (2) of Dem.; the opening bracket is missing)

251. *70·22, p. 441, images/4999.svg
\overleftarrow{R}ʻʻ\subset\beta\cup\iotaʻ\Lambda.Q=\text{Cnv}ʻR:
ʻʻ\subset ==> ʻʻ\text{V}\subset
(Dem., the line citing *70·12; the ebook leaves out the V)

252. *70·22, p. 441, images/4999.svg
(\exists R).(\text{gs}ʻ\text{Cnv}ʻR)ʻʻ\subset\alpha
ʻʻ\subset ==> ʻʻ\text{V}\subset
(Dem., the line citing *32·24·241; the same)

253. *70·22, p. 441, images/4999.svg
(\text{gs}ʻ\text{Cnv}ʻR)ʻʻ\subset\beta
\text{gs}ʻ\text{Cnv}ʻR)ʻʻ\subset ==> \text{sg}ʻ\text{Cnv}ʻR)ʻʻ\text{V}\subset
(the next line; the same, and the print has sg here, not gs)

254. *70·22, p. 441, images/4999.svg
(\exists R).(\text{gs}ʻQ)ʻʻ\subset\alpha
ʻʻ\subset ==> ʻʻ\text{V}\subset
(Dem., the line citing *13·193; the ebook leaves out the V)

255. *70·22, p. 441, images/4999.svg
(\text{gs}ʻQ)ʻʻ\subset\beta
\text{gs}ʻQ)ʻʻ\subset ==> \text{sg}ʻQ)ʻʻ\text{V}\subset
(the next line; the same, and the print has sg here, not gs)

256. *70·22, p. 441, images/4999.svg
\equiv:\overleftarrow{Q}ʻʻ\subset\alpha\cup\iotaʻ\Lambda.\overrightarrow{Q}ʻʻ\subset\beta\cup\iotaʻ\Lambda:(\exists R)
\overleftarrow{Q}ʻʻ\subset\alpha\cup\iotaʻ\Lambda.\overrightarrow{Q}ʻʻ\subset ==> \overleftarrow{Q}ʻʻ\text{V}\subset\alpha\cup\iotaʻ\Lambda.\overrightarrow{Q}ʻʻ\text{V}\subset
(Dem., the line citing *32·23·231; the ebook leaves out the V twice)

257. *70·22, p. 441, images/4999.svg
\equiv:\overleftarrow{Q}ʻʻ\subset\alpha\cup\iotaʻ\Lambda.\overrightarrow{Q}ʻʻ\subset\beta\cup\iotaʻ\Lambda:\\
\overleftarrow{Q}ʻʻ\subset\alpha\cup\iotaʻ\Lambda.\overrightarrow{Q}ʻʻ\subset ==> \overleftarrow{Q}ʻʻ\text{V}\subset\alpha\cup\iotaʻ\Lambda.\overrightarrow{Q}ʻʻ\text{V}\subset
(Dem., the line citing *31·33; the same)

258. *70·3, p. 442, images/5001.svg
\overrightarrow{R}ʻʻ\text{ᗡ}ʻR\alpha\overleftarrow{R}ʻʻ\text{ᗡ}ʻRʻ\subset\beta.\alpha
R\alpha\overleftarrow{R}ʻʻ\text{ᗡ}ʻRʻ\subset ==> R\subset\alpha.\overleftarrow{R}ʻʻ\text{D}ʻR\subset
(1st line of Dem.; the ebook leaves out "⊂" and the dot, and has ᗡ for D and a stray inverted comma)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 232 | p. 239 (DjVu page 261) | p. 226 |
| 233 to 235 | p. 414 (DjVu page 436) | p. 395 |
| 236 | p. 416 (DjVu page 438) | p. 397 |
| 237 | p. 423 (DjVu page 445) | p. 404 |
| 238 to 241 | p. 431 (DjVu page 453) | p. 412 |
| 242, 243 | p. 432 (DjVu page 454) | p. 413 |
| 244 to 247 | p. 434 (DjVu page 456) | p. 415 |
| 248 | p. 435 (DjVu page 457) | p. 416 |
| 249, 250 | p. 436 (DjVu page 458) | p. 417 |
| 251 to 257 | p. 441 (DjVu page 463) | p. 422 |
| 258 | p. 442 (DjVu page 464) | p. 422 |

9 of these 27 places (entries 232, 234, 237, 242 to 244, 248, 250 and 251) are also among the 215 body rows, and two
(entries 239 and 242) are among the 47 tier-2 rows, so they do not add to those counts in
[docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). The human check's sample included two of
the 27 places; no individual answer is published for them. As entries, all 27 are awaiting human check. Four more
places on these pages where the ebook differs, in ✱64·21, ✱64·5, ✱65·15 and ✱70·01, are entries 73 to 76 of
[the report](../vol1.md#2-the-final-report-107-entries).

### In ✱24 and ✱70 to ✱73 (entries 259 to 274)

Entry 259 is on p. 239, the page of entry 232, and was already one of the 215 body rows. The others came up in the work
on the Lean formalization. For them Claude read pp. 443 to 478 of the 1910 print in full beside the ebook's source: the
rest of ✱70, ✱71, ✱72, and ✱73 as far as line (2) of the demonstration of ✱73·13. Six of the entries change a sign or brackets in the statement of a
proposition: ✱71·01, ✱71·02, ✱71·03, ✱71·41, ✱72·27 and ✱72·61. Six are in the demonstrations of ✱70·51 and ✱70·6. Three
correct the number of a proposition, and one adds a missing word. Claude read each line twice on the 1910 page image.
The second edition agrees with the 1910 print at all 16. In the scan of the 1910 print the sign of entry 270 is a thin,
broken stroke, like others on that page; in both scans of the second edition it is clear.

```text
259. *24·51, p. 239, HTML text, just before images/2326.svg
<p class="nind"><b>*24*51</b>.
*24*51 ==> *24·51
(this corrects the bold proposition number, not the image: the ebook has a star for the raised point)

260. *70·51, p. 443, images/5024.svg
\vdash.\text{*32·3}.&\vdash\colon\ldotp\text{Hp}.\supset:
.&\vdash ==> .\supset&\vdash
(line (1) of Dem.; the ebook leaves out the first ⊃)

261. *70·51, p. 443, images/5024.svg
\overrightarrow{S}ʻy\in\in\alpha\cup\iotaʻ\Lambda.\supset.\{\text{sg}
\in\in ==> \in
(line (3) of Dem.; the ebook has ∈ twice)

262. *70·51, p. 443, images/5024.svg
\overrightarrow{R}ʻy,\overrightarrow{S}ʻy\in\in\alpha\cup
\in\in ==> \in
(the line after (4); the same)

263. *70·6, p. 444, images/5035.svg
\vdash:Rʻʻʻ\alpha\supset\alpha\cup\iotaʻ\Lambda.\supset.R_{{\in}}ʻʻ(\alpha\cup\iotaʻ\Lambda)\supset\alpha\cup\iotaʻ\Lambda\cup\iotaʻ\Lambda.\\
\alpha\supset\alpha\cup\iotaʻ\Lambda.\supset.R_{{\in}}ʻʻ(\alpha\cup\iotaʻ\Lambda)\supset\alpha ==> \alpha\subset\alpha\cup\iotaʻ\Lambda.\supset.R_{{\in}}ʻʻ(\alpha\cup\iotaʻ\Lambda)\subset\alpha
(Dem., the line citing *22·66; ⊃ for ⊂ twice. Entry 82 of the report corrects the same slip in the statement)

264. *70·6, p. 444, images/5035.svg
&\supset.R_{{\in}}ʻʻ(\alpha\cup\iotaʻ\Lambda)\supset\alpha\cup\iotaʻ\Lambda &\qquad \text{(4)}\\
\Lambda)\supset\alpha ==> \Lambda)\subset\alpha
(line (4) of Dem.; the same)

265. *70·6, p. 444, images/5035.svg
&\supset\vdash\supset\vdash:\text{Hp}.\supset.\{\text{sg}ʻ(R\mid S)\}ʻʻ\text{V}\supset\alpha
\supset\vdash\supset\vdash:\text{Hp}.\supset.\{\text{sg}ʻ(R\mid S)\}ʻʻ\text{V}\supset\alpha ==> \supset\vdash:\text{Hp}.\supset.\{\text{sg}ʻ(R\mid S)\}ʻʻ\text{V}\subset\alpha
(Dem., the line citing (2) and (4); the same after V, and at the beginning the ebook has "⊃ ⊢" twice)

266. *71·01, p. 449, images/5089.svg
\vdash.1\rightarrow \text{Cls}=\breve{R}(\overrightarrow{R}
\breve{R} ==> \hat{R}
(the print has a circumflex, for the class of all such R. Entry 76 of the report corrects the same slip in *70·01)

267. *71·02, p. 449, images/5090.svg
\vdash.\text{Cls}\rightarrow 1=\breve{R}(\overleftarrow{R}
\breve{R} ==> \hat{R}
(the same)

268. *71·03, p. 449, images/5091.svg
\vdash.1\rightarrow 1=\breve{R}(\overrightarrow{R}
\breve{R} ==> \hat{R}
(the same)

269. *71·41, p. 456, images/5202.svg
\text{D}ʻR=\hat{x}{(\exists y).x=Rʻy} \quad
{(\exists y).x=Rʻy} ==> \{(\exists y).x=Rʻy\}
(the print has curly brackets here; unescaped, they do not show)

270. *72·27, p. 468, images/5357.svg
\text{ᗡ}=\overrightarrow{{\in}·\text{ᗡ}}
{\in}·\text{ᗡ} ==> {\in}\mid \text{ᗡ}
(the print has the sign | of the relative product, as in the first half of the statement. The ebook has a raised point)

271. *72·32, p. 468, HTML text, just before images/5367.svg
<p class="nind"><b>*72*32.</b>
*72*32 ==> *72·32
(this corrects the bold proposition number, not the image, as entry 259 does)

272. *72·61, p. 473, images/5432.svg
\text{ᗡ}ʻSʻ\subset \text{D}ʻR
ʻSʻ\subset ==> ʻS\subset
(the ebook has a stray inverted comma after S)

273. Remark after *72·8, p. 474, HTML text (no image)
The above proposition is used in <a href="#*72·62">*72·62</a>.
<a href="#*72·62">*72·62</a> ==> *73·62
(the ebook has no link target at *73·62, so the new reading has no link)

274. Summary of *73, paragraph defining "correlator", p. 477, HTML text (no image)
Such relation will be called a <i>correlator</i> of
Such relation ==> Such a relation
(the ebook leaves out the word "a")
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 259 | p. 239 (DjVu page 261) | p. 225 |
| 260 | p. 443 (DjVu page 465) | p. 423 |
| 261, 262 | p. 443 (DjVu page 465) | p. 424 |
| 263 to 265 | p. 444 (DjVu page 466) | p. 425 |
| 266 to 268 | p. 449 (DjVu page 471) | p. 429 |
| 269 | p. 456 (DjVu page 478) | p. 435 |
| 270 | p. 468 (DjVu page 490) | p. 446 |
| 271 | p. 468 (DjVu page 490) | p. 447 |
| 272 | p. 473 (DjVu page 495) | p. 451 |
| 273 | p. 474 (DjVu page 496) | p. 453 |
| 274 | p. 477 (DjVu page 499) | p. 455 |

Four of these 16 places (entries 259, 271, 273 and 274) are also among the 215 body rows, and four others (entries 266
to 268 and 272) are among the 47 tier-2 rows, so they do not add to those counts in
[docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). None of the 16 was in the human check's
sample. As entries, all 16 are awaiting human check. Nine more places on pp. 443 to 478 where the ebook differs are
listed already: ✱70·461 to ✱70·62 and ✱72·25 are entries 77 to 84 of
[the report](../vol1.md#2-the-final-report-107-entries), and the demonstration of ✱71·25 has entry 112.

### In ✱73, ✱74 and ✱80 (entries 275 to 288)

These came up in the work on the Lean formalization. For it Claude read pp. 479 to 518 of the 1910 print in full beside
the ebook's source: the rest of ✱73, ✱74, the introduction to the next section, and ✱80. Four of the entries are in the
statement of a proposition: ✱73·52, ✱73·8, ✱74·7 and ✱74·775. Eight are in demonstrations, and the other two correct the
star of a reference. Claude read each line twice on the 1910 page image. The second edition agrees with the 1910 print
at all 14.

```text
275. *73·35, p. 482, images/5543.svg
\alpha=\hat{x}{(\exists y).xRy}:(\exists R).\beta=\hat{y}{(\exists x).xRy}:\\
\hat{x}{(\exists y).xRy}:(\exists R).\beta=\hat{y}{(\exists x).xRy} ==> \hat{x}\{(\exists y).xRy\}:(\exists R).\beta=\hat{y}\{(\exists x).xRy\}
(Dem., the line citing *10·5 and *33·11·111; the print has curly brackets here, twice; unescaped, they do not show)

276. *73·52, p. 485, images/5570.svg
\alpha\subset \text{Cls}ʻ\text{D}ʻR.\supset.(\breve{R})_{\in}ʻʻ
\text{Cls}ʻ ==> \text{Cl}ʻ
(the print has Cl, for the class of all sub-classes of D‘R, as the ebook has in the demonstration)

277. *73·8, p. 487, images/5589.svg
\vdash:(\text{ᗡ}ʻR\subset \beta.\beta\subset \text{D}ʻR.\kappa
\vdash:( ==> \vdash:
(the print has no bracket here, and the ebook does not close it. Printed p. 487; the ebook's page marker places this image on p. 486)

278. *74·251, p. 492, images/5656.svg
&[\text{**74·161·24}]
**74 ==> *74
(the reference; the ebook has the star twice)

279. *74·53, p. 495, images/5686.svg
\supset.y\in \text{ᗡ}ʻ{(Sʻʻ\beta)\upharpoonleft S}.\\
{(Sʻʻ\beta)\upharpoonleft S} ==> \{(Sʻʻ\beta)\upharpoonleft S\}
(1st line of Dem.; the print has curly brackets here; unescaped, they do not show)

280. *74·53, p. 495, images/5686.svg
\upharpoonleft S\}ʻy=y (&\qquad \text{(1)}\\
y (& ==> y &
(line (1) of Dem.; the print has no bracket after "= y", and the ebook does not close it)

281. *74·7, p. 496, images/5697.svg
\text{Cls}.P\mid Q=Pʻ\mid Q.\supset.P\upharpoonright \text{D}ʻQ=Pʻ\upharpoonright \text{D}ʻQ
Pʻ\mid Q.\supset.P\upharpoonright \text{D}ʻQ=Pʻ\upharpoonright ==> P'\mid Q.\supset.P\upharpoonright \text{D}ʻQ=P'\upharpoonright
(the statement; the print has P with an accent, P′, for a second relation. The ebook has an inverted comma, the sign that PM reads as "of," in both places)

282. *74·7, p. 496, images/5698.svg
\mid \breve{Q}=Pʻ\mid Q\mid \breve{Q}.\\
Pʻ ==> P'
(1st line of Dem.; the same. The ebook has the accent in the 2nd line)

283. *74·775, p. 498, images/5722.svg
\upharpoonright \lambda\in {(Q\Arrowvert \breve{R})ʻʻ\lambda}\overline{\text{ sm }}\lambda \quad[\text{*74·773}]
{(Q\Arrowvert \breve{R})ʻʻ\lambda} ==> \{(Q\Arrowvert \breve{R})ʻʻ\lambda\}
(the print has curly brackets here; unescaped, they do not show. The ebook has them in the Summary, p. 491)

284. *80·74, p. 515, images/5932.svg
={M\upharpoonright (\kappa\cup \lambda)}\upharpoonright -\lambda\\
{M\upharpoonright (\kappa\cup \lambda)} ==> \{M\upharpoonright (\kappa\cup \lambda)\}
(Dem., the line citing *35·31; the same)

285. *80·83, p. 517, images/5950.svg
\}\alpha.\lambda{(-\iotaʻ\Lambda)\upharpoonleft P_{\Delta}}\beta.\\
{(-\iotaʻ\Lambda)\upharpoonleft P_{\Delta}} ==> \{(-\iotaʻ\Lambda)\upharpoonleft P_{\Delta}\}
(Dem., the line after the one that cites *35·1 and *51·15; the same, before β. The ebook has the brackets before α)

286. *80·91, p. 517, images/5955.svg
\dot{s}ʻ\breve{Q}\{(\exists w).w\in \iotaʻy\cup \iotaʻz.
\breve{Q} ==> \hat{Q}
(Dem., the line after the one that cites *71·6 and *80·14; the print has a circumflex, for the class of all such Q. The ebook has the sign for the converse)

287. *80·91, p. 517, images/5955.svg
\dot{s}ʻ\breve{Q}\{Q=(Mʻy)\downarrow y.\lor.
\breve{Q} ==> \hat{Q}
(the next line; the same)

288. Paragraph before *80·92, p. 518, HTML text (no image)
<p>80·9·91 can be extended, by precisely similar proofs, to any finite
80·9·91 ==> *80·9·91
(the star before 80·9·91)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 275 | p. 482 (DjVu page 504) | p. 461 |
| 276 | p. 485 (DjVu page 507) | p. 463 |
| 277 | p. 487 (DjVu page 509) | p. 465 |
| 278 | p. 492 (DjVu page 514) | p. 470 |
| 279, 280 | p. 495 (DjVu page 517) | p. 472 |
| 281, 282 | p. 496 (DjVu page 518) | p. 473 |
| 283 | p. 498 (DjVu page 520) | p. 475 |
| 284 | p. 515 (DjVu page 537) | p. 493 |
| 285 | p. 517 (DjVu page 539) | p. 494 |
| 286, 287 | p. 517 (DjVu page 539) | p. 495 |
| 288 | p. 518 (DjVu page 540) | p. 495 |

One of these 14 places (entry 288) is also among the 215 body rows, and two others (entries 276 and 277) are among the
47 tier-2 rows, so they do not add to those counts in
[docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). None of the 14 was in the human check's
sample. As entries, all 14 are awaiting human check. Three more places on pp. 479 to 518 where the ebook differs are
listed already: ✱73·801 and ✱80·13 are entries 85 and 86 of [the report](../vol1.md#2-the-final-report-107-entries), and
the demonstration of ✱73·701 has entry 145.

### In the Summary of ✱30 and in ✱32 to ✱38 (entries 289 to 327)

None of these 39 places was new. Earlier comparisons of the ebook with the print had found all of them, 28 of them by
the program that found entries 194 to 199. An OpenAI model then read every demonstration in ✱30 to ✱71 for lines that
are false, for the most part in the ebook's text. It named 29 of the 39 places: some have false lines, the others are
slips it noted on the way. Claude read each line it named on the page image, to see whether the slip is the print's or
the ebook's. The model did not name the places of the other ten, entries 289 to 295, 297, 300 and 308, which are also
in ✱30 to ✱38.

Fourteen of the entries are in the statement of a proposition, two are in definitions, 15 are in demonstrations and
eight are in paragraphs and remarks between the propositions. Claude read each line on the 1910 page image once in its
place and twice more as a strip by itself. The second edition agrees with the 1910 print at all 39.

These pages, 247 to 313, were [not read in full](#how-much-of-volume-i-was-read): Claude compared selected passages
with the ebook's source.

```text
289. Paragraph after *30·37, p. 247, images/2452.svg
In the hypothesis, \(\exists!Rʻy\) might be replaced by
\exists! ==> \text{E}!
(the print has E!, which PM uses of a description, as at entries 27 to 36 of the report)

290. Paragraph after *30·37, p. 247, images/2453.svg
\(\exists!Rʻz\), but one or other of them is essential.
\exists! ==> \text{E}!
(the same)

291. Paragraph after *30·37, p. 247, images/2452.svg and images/2453.svg
implies \(\exists!Rʻy\) and \(\exists!Rʻz\) (these are
\exists!Rʻy\) and \(\exists! ==> \text{E}!Rʻy\) and \(\text{E}!
(the same, twice)

292. 1st displayed line after *30·37, p. 247, images/2458.svg
\vdash:\exists!Rʻy.y=Sʻw.
\exists! ==> \text{E}!
(the same)

293. 2nd displayed line after *30·37, p. 247, images/2460.svg
\vdash:\exists x!RʻTʻv.Tʻv=Sʻw.
\exists x! ==> \text{E}!
(the same; the ebook also has an x after ∃)

294. Last paragraph before *30·41 in the Summary of *30, p. 248, images/2452.svg
relations for which \(\exists!Rʻy\) is always true.
\exists! ==> \text{E}!
(the same)

295. Last paragraph before *30·41 in the Summary of *30, p. 248, images/2452.svg
that \(\exists!Rʻy\) is always true, we have, in virtue of
\exists! ==> \text{E}!
(the same)

296. *32·3, p. 259, images/2624.svg
\vdash.{\text{sg}ʻ(R\dot{\cap}S)}ʻy=\overrightarrow{R}ʻy
{\text{sg}ʻ(R\dot{\cap}S)} ==> \{\text{sg}ʻ(R\dot{\cap}S)\}
(the print has curly brackets here; unescaped, they do not show. The ebook has them in Dem.)

297. Remark after *32·3, p. 259, HTML text (no image)
<p>Notice that we do not have
Notice ==> Note
(the print has "Note that we do not have")

298. *32·31, p. 259, images/2627.svg
\{\text{gs}ʻ(R\dot{\cap}S)\}ʻx=\overleftarrow{R}ʻx\cap \overleftarrow{R}ʻx
\cap \overleftarrow{R} ==> \cap \overleftarrow{S}
(the statement. With R in both places it is false)

299. *32·33, p. 259, images/2629.svg
\{\text{gs}ʻ(R\unicode{x228d}S)\}ʻx=\overleftarrow{R}ʻx\cup \overleftarrow{R}ʻx
\cup \overleftarrow{R} ==> \cup \overleftarrow{S}
(the statement; the same)

300. *33·02, p. 262, images/2664.svg
\(\text{ᗡ}=\hat{\beta}\hat{R}[\hat{\beta}=\hat{y}
[\hat{\beta} ==> [\beta
(the definition of ᗡ; the print has no circumflex over the second β. The ebook has it right in the Summary)

301. *33·263, p. 265, images/2711.svg
[\text{*10*28*27}] &\supset :(x):
*10*28*27 ==> *10·28·27
(2nd line of Dem., the reference)

302. *33·45, p. 268, images/2746.svg
.y\in \text{ᗡ}ʻR\subset \text{ᗡ}ʻS.xSy
ʻR\subset ==> ʻR\cup
(Dem., the line citing *5·32)

303. *34·2, p. 270, images/2777.svg
[\text{*34·11}] &\equiv.(\exists y).y\breve{R}z.x\breve{S}y.
*34·11 ==> *31·11
(3rd line of Dem., the reference)

304. *34·23, p. 271, images/2785.svg
\vdash.\text{34·1}.\supset
34·1 ==> *34·1
(1st line of Dem., the star before 34·1)

305. *34·34, p. 273, images/2808.svg
R\mid S \unicode{x2abd} P Q\)</p>
P Q ==> P\mid Q
(the statement; the print has the sign | of the relative product between P and Q)

306. *34·34, p. 273, images/2809.svg
x(R S)z . \supset . x(P Q)z
(R S)z . \supset . x(P Q) ==> (R\mid S)z . \supset . x(P\mid Q)
(line (2) of Dem.; the same, twice. In the scan of the 1910 print the strokes are broken here; they are whole in the second edition)

307. *34·7, p. 276, images/2847.svg
\text{Cnv}(S\mid \breve{S})&=(\text{Cnv}\breve{S})\mid
\text{Cnv}(S\mid \breve{S})&=(\text{Cnv}\breve ==> \text{Cnv}ʻ(S\mid \breve{S})&=(\text{Cnv}ʻ\breve
(1st line of Dem.; the print has the inverted comma after Cnv, twice. Entry 39 of the report makes the same change in the statement)

308. *35·01 in the Summary of *35, p. 278, images/2872.svg
\(\alpha \upharpoonright R =\hat{x}\hat{y}
\upharpoonright ==> \upharpoonleft
(the sign for a limited domain, which this line defines; the ebook has it right on p. 280)

309. *35·26, p. 282, images/2942.svg
&=\{(\alpha\upharpoonleft R)\mid S)\}\upharpoonright \beta
\mid S) ==> \mid S
(the statement, 2nd line; the print has no round bracket after S)

310. *35·831, p. 287, images/3018.svg
x{\dot{-}(\alpha\uparrow \beta)}y.&\equiv
{\dot{-}(\alpha\uparrow \beta)} ==> \{\dot{-}(\alpha\uparrow \beta)\}
(1st line of Dem.; the print has curly brackets here; unescaped, they do not show)

311. *36·22, p. 292, images/3068.svg
\mid (Q\unicode{x0294f}\alpha)\unicode{x0294f}(P\mid Q)
\alpha)\unicode{x0294f} ==> \alpha)\unicode{x2abd}
(the statement; the print has the sign of inclusion for relations)

312. *36·24, p. 292, images/3071.svg
\vdash:\alpha\subset \beta.\supset.P\unicode{x0294f}\alpha\unicode{x0294f}P\unicode{x0294f}\beta
\alpha\unicode{x0294f}P ==> \alpha\unicode{x2abd}P
(the same)

313. *36·241, p. 292, images/3072.svg
\vdash:P\unicode{x0294f}Q.\supset.P\unicode{x0294f}\alpha\unicode{x0294f}Q\unicode{x0294f}\alpha
P\unicode{x0294f}Q.\supset.P\unicode{x0294f}\alpha\unicode{x0294f}Q ==> P\unicode{x2abd}Q.\supset.P\unicode{x0294f}\alpha\unicode{x2abd}Q
(the same, twice)

314. *36·35, p. 292, images/3085.svg
(P\unicode{x0294f}\alpha)^{2}\unicode{x0294f}(P^{2})
^{2}\unicode{x0294f} ==> ^{2}\unicode{x2abd}
(the same)

315. *37·2, p. 298, images/3174.svg
x\in \alpha Pʻʻ\alpha.\supset.x\in Pʻʻ\beta
\in \alpha P ==> \in P
(last line of Dem.; the print has no α before P)

316. *37·202, p. 298, images/3176.svg
\vdash:a\subset \beta.P\unicode{x2abd}Q.\supset.Pʻʻ\alpha
:a\subset ==> :\alpha\subset
(the statement; the print has a Greek α)

317. *37·231, p. 299, images/3187.svg
\hat{x}{(\exists y).y\in \hat{z}(\phi!z).xRy}=Rʻʻ
{(\exists y).y\in \hat{z}(\phi!z).xRy} ==> \{(\exists y).y\in \hat{z}(\phi!z).xRy\}
(the line of Dem. citing *20·2; the print has curly brackets here; unescaped, they do not show)

318. *37·24, p. 299, images/3189.svg
\supset_{x}:(\exists x,\beta).y\in \beta.xRy:
\exists x, ==> \exists y,
(Dem., the line citing *11·23)

319. *37·29, p. 301, images/3202.svg
\supset\vdash.~(\exists y).y\in \Lambda.xRy.
.~( ==> .{\sim}(
(2nd line of Dem.; the print has ∼. The character ~ alone gives a space)

320. *37·341, p. 302, images/3219.svg
\vdash.{\text{Cnv}ʻ(P\mid Q)}_{\in}=
{\text{Cnv}ʻ(P\mid Q)} ==> \{\text{Cnv}ʻ(P\mid Q)\}
(the statement; the print has curly brackets here; unescaped, they do not show)

321. *37·501, p. 305, images/3261.svg
\supset:y\in \text{ᗡ}ʻR.\supset.y\in RʻʻRʻʻ\beta &
\in Rʻʻ ==> \in \breve{R}ʻʻ
(line (1) of Dem.; the print has the sign for the converse)

322. *37·601, p. 306, images/3268.svg
\hat{x}{(\exists y).y\in \text{V}.x=Rʻy}
{(\exists y).y\in \text{V}.x=Rʻy} ==> \{(\exists y).y\in \text{V}.x=Rʻy\}
(line (1) of Dem.; the print has curly brackets here; unescaped, they do not show)

323. *37·66, p. 307, images/3279.svg
\vdash:(\exists y).\gamma\subset \beta.\alpha=Rʻʻ\gamma.
\exists y ==> \exists \gamma
(line (2) of Dem.)

324. *37·76, p. 310, images/3313.svg
\supset:(\exists y).y\in \beta.a=\overrightarrow{R}ʻy:
.a= ==> .\alpha=
(1st line of Dem.; the print has a Greek α)

325. *37·79, p. 310, images/3321.svg
\hat{\alpha}\{\exists y).\alpha=\overrightarrow{R}ʻy\}
\{\exists y) ==> \{(\exists y)
(the statement; the ebook leaves out the opening bracket)

326. *38·3, p. 313, images/3378.svg
.\gamma=\alpha\unicode{x2640}_{,,}\gamma\}=\hat{\gamma}
_{,,}\gamma ==> _{,,}y
(the statement, 2nd member)

327. *38·3, p. 313, images/3378.svg
y).\gamma\in \beta.\gamma=\unicode{x2640}yʻʻ\alpha\}
.\gamma\in ==> .y\in
(the statement, 3rd member; the same image)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 289 to 293 | p. 247 (DjVu page 269) | p. 234 |
| 294, 295 | p. 248 (DjVu page 270) | p. 234 |
| 296, 297 | p. 259 (DjVu page 281) | p. 245 |
| 298, 299 | p. 259 (DjVu page 281) | p. 246 |
| 300 | p. 262 (DjVu page 284) | p. 249 |
| 301 | p. 265 (DjVu page 287) | p. 252 |
| 302 | p. 268 (DjVu page 290) | p. 254 |
| 303 | p. 270 (DjVu page 292) | p. 257 |
| 304 | p. 271 (DjVu page 293) | p. 257 |
| 305, 306 | p. 273 (DjVu page 295) | p. 259 |
| 307 | p. 276 (DjVu page 298) | p. 262 |
| 308 | p. 278 (DjVu page 300) | p. 265 |
| 309 | p. 282 (DjVu page 304) | p. 268 |
| 310 | p. 287 (DjVu page 309) | p. 274 |
| 311 to 314 | p. 292 (DjVu page 314) | p. 278 |
| 315 | p. 298 (DjVu page 320) | p. 283 |
| 316 | p. 298 (DjVu page 320) | p. 284 |
| 317, 318 | p. 299 (DjVu page 321) | p. 285 |
| 319 | p. 301 (DjVu page 323) | p. 286 |
| 320 | p. 302 (DjVu page 324) | p. 287 |
| 321 | p. 305 (DjVu page 327) | p. 290 |
| 322 | p. 306 (DjVu page 328) | p. 291 |
| 323 | p. 307 (DjVu page 329) | p. 292 |
| 324 | p. 310 (DjVu page 332) | p. 294 |
| 325 | p. 310 (DjVu page 332) | p. 295 |
| 326, 327 | p. 313 (DjVu page 335) | p. 298 |

Seven of these 39 places (entries 302, 303, 314, 315, 318, 319 and 323) are also among the 215 body rows, and ten others
(entries 298 to 300, 309, 311, 312, 316 and 325 to 327) are among the 47 tier-2 rows, the last two of them on one
row, so they do not add to those counts in [docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050).
The place of entry 308, ✱35·01, is named there too: it is one of the four where a crop check of 83 other rows picked the
print. The human check's sample included two of the 39 places; no individual answers are published for them. As entries,
all 39 are awaiting human check. Eighteen more places in ✱30 to ✱38 where the ebook differs, from ✱30·12 to ✱38·131, are
entries 27 to 44 of [the report](../vol1.md#2-the-final-report-107-entries), and the demonstration of ✱31·16 has entries
109, 115 and 116.

### In ✱35·89 (entry 328)

This entry is about brackets in the last line of the demonstration. It came up when the ebook was compared with the
1910 print at the places that Linsky's *The Evolution of* Principia Mathematica (2011) lists as changed in the second
edition; the first line of ✱35·89 is one of them, and the demonstration was read along with it. The brackets do not
change the meaning. Claude read the line on the 1910 page image on three occasions. The second edition agrees with the
1910 print.

```text
328. *35·89, p. 289, images/3032.svg
{\sim}\exists !\beta.\supset:{\sim}[x\{(\alpha\uparrow
\exists !\beta ==> (\exists !\beta)
(last line of Dem.; the print has round brackets here)
```

| Entry | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 328 | p. 289 (DjVu page 311) | p. 275 |

**The entry is not about the statement of ✱35·89, which is wrong in the 1910 print and right in the ebook.** The print
has "(α ↑ β) | (β ↑ γ) = (β ↑ γ)", which is false when α is empty and β and γ are not. The authors corrected the last
part to "α ↑ γ" in the "Additional Errata to Volume I" (p. 289, 1st line; one of [the 42
above](#the-published-errata-and-the-ebook)). The ebook has that correction, and so has the corrected file that was
sent. The line of entry 328 is not among the 215 body rows or the 47 tier-2 rows, and it was not in the human check.
The entry is awaiting human check.

### In ✱9 to ✱24, ✱81 to ✱88 and ✱90 to ✱97 (entries 329 to 434)

Of these 106 places, 103 were not new. Earlier comparisons of the ebook with the print had found them, 75 of them by
the program that found entries 194 to 199. An OpenAI model then read the demonstrations of ✱9 to ✱25, ✱80 to ✱88 and
✱90 to ✱97 for lines that are false, for the most part in the ebook's text. It named 87 of the 106 places: some have
false lines, the others are slips it noted on the way. Claude read each line it named on the page image, to see
whether the slip is the print's or the ebook's. Three of the 87 were on none of our earlier lists: entry 405, and
entries 389 and 390, where the ebook has the sign for a converse in place of a circumflex. The other 19 places (335,
339 to 342, 360, 362, 365, 400, 401, 404, 419, 420, 425, 427 and 429 to 432) came from the earlier lists and were
checked during the same work.

Fifteen of the entries are in the statement of a proposition and one is in the hint after a statement, five are in
definitions, 65 are in demonstrations, and 20 are in paragraphs, remarks and displayed lines between the propositions.
Claude read each line on the 1910 page image. The second edition agrees with the 1910 print at all 106.

These pages too were [not read in full](#how-much-of-volume-i-was-read), apart from those listed there: Claude
compared selected passages with the ebook's source. The same holds for all the pages from p. 519 on.

```text
329. *9·5, p. 141, images/1230.svg
p\lor \phi x.\supset .q\lor \phi y &\qquad \text{(1)}\\
\text{(1)} ==> \text{(2)}
(2nd line of Dem., the number of the line; the next line cites it as (2))

330. *11·32 in the Summary of *11, p. 158, HTML text (no image)
analogue of <a href="#*10·21">*10·21</a>. *11·33·34·341
<a href="#*10·21">*10·21</a> ==> <a href="#*10·27">*10·27</a>
(the reference in the remark after it)

331. *11·11, p. 159, images/1408.svg
<b>*11·11.</b> If \(\phi(x,y)\) is true whatever
\phi(x,y) ==> \phi(z,w)
(the statement; as the ebook has it, z and w do not occur in the function)

332. *14·131, p. 187, images/1671.svg
[\text{*4·3.*13·6.*11·11·341}]
*13·6 ==> *13·16
(3rd line of the second proof, the reference; there is no *13·6)

333. *14·142, p. 187, images/1674.svg
[\text{*3·27.*13·195}] &\supset\colon\ldotp a=({℩}x)(\phi x)
\phi x ==> \psi x
(last line of Dem.)

334. *14·15, p. 188, images/1680.svg
\phi x . \equiv_{x} . x \equiv b &&\qquad \text{(1)}
x \equiv b ==> x = b
(line (1) of Dem.)

335. *21·3 in the Summary of *21, p. 213, images/1906.svg
\(\vdash:x{\hat{x}\hat{y}\psi(x,y)}y.\equiv.\psi(x,y)\)
x{\hat{x}\hat{y}\psi(x,y)}y ==> x\{\hat{x}\hat{y}\psi(x,y)\}y
(the print has curly brackets here; unescaped, they do not show)

336. Summary of *22, list of the ten postulates, p. 218, images/2006.svg
\(\vdash . a \cap \text{V} = \alpha\)
. a \cap ==> . \alpha \cap
(II b; the print has a Greek α)

337. Summary of *22, list of the ten postulates, p. 218, images/2007.svg
\(\vdash . a \cup \beta = \beta \cup \alpha\)
. a \cup ==> . \alpha \cup
(III a; the print has a Greek α)

338. *24·21·22 in the Summary of *24, p. 230, images/2219.svg
(\(\alpha\cap - \alpha = \text{V})\)
\alpha\cap ==> \alpha\cup
(the law of excluded middle. The ebook has the sign right in *24·22 on p. 232)

339. *24·23·24·26·27 in the Summary of *24, p. 230, images/304.svg
give the properties of \(\text{V}\) and
\text{V} ==> \Lambda
(the print has "of Λ and V"; the next entry is the other half)

340. *24·23·24·26·27 in the Summary of *24, p. 230, images/34.svg
\(\Lambda\) with respect to addition and multiplication
\Lambda ==> \text{V}
(the same)

341. *24·03, p. 231, images/2230.svg
\quad\text{Df} \quad\text{Df}\)
\text{Df} \quad\text{Df} ==> \text{Df}
(the print has "Df" once)

342. *24·102, p. 231, images/2234.svg
&[\text{*24·01)}] &\equiv\colon\hat{z}(\phi z)=\text{V}
\text{*24·01)} ==> \text{(*24·01)}
(4th line of Dem.; the ebook leaves out the opening bracket)

343. *24·105, p. 231, images/2240.svg
\supset\vdash\colon x{\sim}\in\text{V}.\equiv.x\in\text{V}
{\sim}\in\text{V} ==> {\sim}\in\Lambda
(line (1) of Dem.; as the ebook has it, the line is false)

344. *24·3, p. 232, images/2261.svg
(x \in \alpha.x{\sim}\beta)\colon
x{\sim}\beta ==> x{\sim}\in\beta
(2nd line of Dem.; the ebook leaves out the sign of membership)

345. *24·42, p. 235, images/2294.svg
[\text{*24·411}]  \equiv.\alpha\subset\gamma
*24·411 ==> *24·41
(2nd line of Dem., the reference; *24·411 needs β ⊂ α)

346. *24·431, p. 235, images/2298.svg
[\text{*22·68}] &=(\alpha\cap\gamma)\cup(\gamma\cap\beta)\cup(\alpha - \gamma)\cup(\gamma - \gamma)
\alpha\cap\gamma ==> \alpha\cap\beta
(2nd line of Dem.; as the ebook has it, the line is false)

347. *24·431, p. 235, images/2298.svg
[\text{*24·21}] &=(\alpha\cap\gamma)\cup(\gamma\cap\beta)
\alpha\cap\gamma ==> \alpha\cap\beta
(3rd line of Dem.; the same)

348. *24·431, p. 235, images/2298.svg
=(\alpha\cap\gamma)\cup(\gamma\cap\beta)\cup(\alpha - \gamma)\\
\alpha\cap\gamma ==> \alpha\cap\beta
(4th line of Dem.; the same)

349. *24·431, p. 235, images/2298.svg
&=(\alpha\cap\gamma)\cup(\alpha - \gamma)\cup(\beta\cap - \gamma)
(\alpha\cap\gamma)\cup(\alpha - \gamma)\cup(\beta\cap - \gamma) ==> (\alpha\cap\beta)\cup(\alpha - \gamma)\cup(\beta\cap\gamma)
(last line of Dem., the first and the last term)

350. *24·48, p. 237, images/2309.svg
.\xi\cap\alpha=\xi.xi'\cap\alpha=\xi'
.xi' ==> .\xi'
(line (3) of Dem.; the ebook has the letters xi')

351. *24·48, p. 237, images/2309.svg
\eta\subset\beta.\supset.\eta\cap\alpha\supset\alpha\cap\beta
\alpha\supset\alpha ==> \alpha\subset\alpha
(the line of Dem. citing *22·48)

352. *24·48, p. 237, images/2309.svg
\eta\subset\beta.\alpha\cap\beta=\lor.\supset
\lor ==> \Lambda
(the line of Dem. citing *22·55)

353. *24·48, p. 237, images/2309.svg
\text{Hp}\colon\xi\cup\eta=\xi'\cup\eta'.\supset.\xi=\xi'
\text{Hp}\colon ==> \text{Hp}.\supset\colon
(line (8) of Dem.; the ebook leaves out the first ⊃)

354. *24·493, p. 238, images/2320.svg
.- \beta\cup - \gamma=\lor.
\lor ==> \text{V}
(1st line of Dem.)

355. *24·6, p. 240, images/2340.svg
\supset.{\sim}(\beta\supset\alpha)
\beta\supset ==> \beta\subset
(1st line of Dem.)

356. *81·11, p. 520, images/5970.svg
[\text{*30·32.*3·11}] &\supset.xR
*3·11 ==> *31·11
(2nd line of Dem., the reference)

357. *81·26, p. 523, images/5997.svg
[\text{*24·41}]  &\qquad\qquad\quad = \mu   &\qquad \text{(2)}\\
\text{(2)} ==> \text{(3)}
(Dem., the line citing *24·41, the number of the line; line (5) cites (3))

358. *82·21, p. 525, images/6011.svg
\vdash.\text{35·441·65}.
35·441 ==> *35·441
(4th line of Dem., the star before 35·441)

359. Paragraph before *82·4, p. 528, HTML text (no image)
are lemmas for <a href="#*82·43">*83·43</a>,
*83·43 ==> *82·43
(the reference; the ebook links it to *82·43)

360. Summary of *83, paragraph on *83·5 to *83·58, p. 532, HTML text (no image)
<a href="#*83·58">*·58</a>) on changing
*·58 ==> ·58
(the print has no star before the abbreviated number)

361. *83·42, p. 534, images/6103.svg
\text{ᗡ}ʻ(\breve{\iota}\upharpoonright ʻʻ\alpha) &\qquad \text{(3)}
ʻʻ ==> \iotaʻʻ
(line (3) of Dem.; the ebook leaves out an ι)

362. *83·52, p. 534, images/6112.svg
.{R\dot{-}(Rʻ\alpha)\downarrow \alpha}\unicode{x228d}x
{R\dot{-}(Rʻ\alpha)\downarrow \alpha} ==> \{R\dot{-}(Rʻ\alpha)\downarrow \alpha\}
(the print has curly brackets here; unescaped, they do not show)

363. *83·74, p. 539, images/6148.svg
\mu\cup sʻ\lambda=u\cup sʻ\lambda
=u ==> =\nu
(the line of Dem. citing *24·481; the print has a Greek ν)

364. *83·74, p. 539, images/6148.svg
(\cup sʻ\lambda)ʻ\mu=(\cup sʻ\lambda)ʻu
ʻu ==> ʻ\nu
(line (2) of Dem.; the same)

365. Remark after *83·904, p. 539, HTML text (no image)
*83·9·904 leads to an inductive
leads ==> lead
(the print has "lead")

366. *84·5, p. 546, images/6245.svg
\text{ᗡ}ʻR\in \text{Cls}^{2}\,\text{excl}\)</p>
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(the statement; the print has "Cls ex² excl", the exclusive classes of existent classes)

367. *84·5, p. 546, images/6246.svg
\text{Cls}^{2}\,\text{excl}\colon\colon
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(last line of Dem.; the same)

368. Remark after *84·5, p. 546, images/6247.svg
\text{ᗡ}ʻR\in\text{Cls}^{2}\,\text{excl}
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(the first place in the remark; the same)

369. Remark after *84·5, p. 546, images/6253.svg
\text{ᗡ}ʻR\in \text{Cls}^{2}\,\text{excl}\).</p>
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(the second place; the same)

370. *84·52, p. 547, images/6256.svg
\overrightarrow{R}ʻʻ\kappa\in \text{Cls}^{2}\,\text{excl}\)</p>
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(the statement; the print has "Cls ex² excl", the exclusive classes of existent classes)

371. *85·53 in the Summary of *85, p. 551, images/6306.svg
P_{\Delta}ʻ\alpha=\breve{s}
\breve{s} ==> \dot{s}
(the print has the dotted s, the sum of a class of relations; the ebook has it right on p. 557)

372. *85·61 in the Summary of *85, p. 551, images/6309.svg
{\in}_{\Delta}ʻ\kappa=\breve{s}ʻʻ\text{D}
\breve{s} ==> \dot{s}
(the same)

373. *85·245, p. 553, images/6341.svg
\text{ᗡ}ʻ\dot{s}\text{D}ʻX=sʻ\kappa
\dot{s}\text{D} ==> \dot{s}ʻ\text{D}
(last line of Dem.; the ebook leaves out an inverted comma)

374. *85·31, p. 554, images/6353.svg
&\supset\vdash\colon\ldotp\text{Hp(2)}.\supset:z\in\alpha.\supset_{z}.Nʻz
&\supset\vdash ==> &\vdash
(line (4) of Dem.; the print has no ⊃ after "Similarly")

375. *85·33, p. 555, images/6356.svg
\dot{s}\text{D}ʻ M=\dot{s}ʻ \text{D}ʻ N
\dot{s}\text{D} ==> \dot{s}ʻ \text{D}
(the statement; the ebook leaves out an inverted comma)

376. *85·45, p. 556, images/6367.svg
=(\iotaʻ{\in}_{\Delta}ʻ\kappa\cup
=(\iota ==> =\iota
(line (3) of Dem.; the print has no bracket there)

377. *85·51, p. 557, images/6376.svg
=P \unicode{x21A7} \quad[\text{*80·45.(*85·5)}]
\unicode{x21A7} ==> \unicode{x21A7} x
(the statement; the ebook leaves out the x)

378. *85·81, p. 560, images/6403.svg
(\breve{s}ʻ\text{D}ʻR)\upharpoonright \beta=RʻTʻ\beta
\breve{s} ==> \dot{s}
(the statement; the dotted s, as at *85·53)

379. *85·81, p. 560, images/6404.svg
\beta\in\lambda.\supset.\exists!Tʻ\beta:
\exists! ==> \text{E}!
(line (1) of Dem.; the print has E!, as *14·21 gives)

380. *85·81, p. 560, images/6404.svg
\beta\in\lambda.\supset.\exists!RʻTʻ\beta.
\exists! ==> \text{E}!
(the line of Dem. citing *83·22; the same)

381. *85·81, p. 560, images/6404.svg
RʻTʻ\beta\unicode{x2abd}\breve{s}ʻDʻR.
\breve{s} ==> \dot{s}
(the line of Dem. citing *33·43)

382. *85·81, p. 560, images/6404.svg
\upharpoonright \beta \upharpoonright (\breve{s}ʻDʻR)\upharpoonright \beta
\beta \upharpoonright (\breve{s} ==> \beta \unicode{x2abd} (\dot{s}
(the line of Dem. citing *35·461, the sign of inclusion and the s)

383. *85·81, p. 560, images/6404.svg
RʻTʻ\beta\unicode{x2abd}(\breve{s}ʻ\text{D}ʻR)
\breve{s} ==> \dot{s}
(line (4) of Dem.)

384. *85·81, p. 560, images/6404.svg
DʻR=\breve{M}\{(\exists \gamma)
\breve{M} ==> \hat{M}
(the line of Dem. citing *83·23)

385. *85·81, p. 560, images/6404.svg
\supset:x(\breve{s}ʻ\text{D}ʻR)y
\breve{s} ==> \dot{s}
(the line of Dem. citing *41·11)

386. *85·81, p. 560, images/6404.svg
\supset:x{(\breve{s}ʻ\text{D}ʻR)\upharpoonright \beta}y
{(\breve{s}ʻ\text{D}ʻR)\upharpoonright \beta} ==> \{(\dot{s}ʻ\text{D}ʻR)\upharpoonright \beta\}
(line (5) of Dem., the s; and the print has curly brackets here; unescaped, they do not show)

387. *85·81, p. 560, images/6404.svg
&x{(\breve{s}ʻ\text{D}ʻR)\upharpoonright \beta}y
{(\breve{s}ʻ\text{D}ʻR)\upharpoonright \beta} ==> \{(\dot{s}ʻ\text{D}ʻR)\upharpoonright \beta\}
(the line of Dem. after (5) and (6); the same)

388. Summary of *88, 3rd displayed line, p. 561, images/6405.svg
&(P).\exists!P_{\Delta}ʻ\text{ᗡ}ʻ\\
ʻ\text{ᗡ}ʻ ==> ʻ\text{ᗡ}ʻP
(the ebook leaves out the last P)

389. Summary of *88, the definition of Rel Mult, p. 561, images/6408.svg
\text{Rel Mult}=\breve{P}\{
\breve{P} ==> \hat{P}
(the ebook has it right in *88·01)

390. Summary of *88, the definition of Cls² Mult, p. 561, images/6409.svg
\text{Mult}=\breve{\kappa}\{
\breve{\kappa} ==> \hat{\kappa}
(the ebook has it right in *88·02)

391. *88·12, p. 563, images/6426.svg
\supset _{\lambda }.\supset. \exists !P
.\supset. \exists ==> . \exists
(the line of Dem. before (2); the print has only one ⊃ before ∃!P)

392. *88·31, p. 564, images/6444.svg
\colon &\kappa\in \text{Cls}^{2}\,\text{excl}
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(1st line of Dem.; the print has "Cls ex² excl", the exclusive classes of existent classes)

393. *88·31, p. 564, images/6444.svg
&\kappa\in \text{Cls}^{2}\,\text{excl}.\supset_{\kappa}:(
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(2nd line of Dem.; the same)

394. *88·33, p. 564, images/6448.svg
\text{Cls}^{2}\,\text{excl}.\supset.\kappa
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(line (2) of Dem.; the same)

395. *88·33, p. 564, images/6448.svg
\supset\vdash:\kappa\in \text{Cls}^{2}\,\text{excl}.R
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(line (3) of Dem.; the same)

396. *88·33, p. 564, images/6448.svg
\supset\vdash:\kappa\in \text{Cls}^{2}\,\text{excl}.\exists
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(the line of Dem. citing *10·11·28·35; the same)

397. *88·33, p. 564, images/6448.svg
\supset:\kappa\in \text{Cls}^{2}\,\text{excl}
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(the line of Dem. citing *10·1; the same)

398. *88·34, p. 565, images/6450.svg
& \kappa\in \text{Cls}^{2}\,\text{excl}
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(Dem., the line after *84·14; the same)

399. *88·35, p. 565, images/6452.svg
\in \text{Cls}^{2}\,\text{excl}.\\
\text{Cls}^{2}\,\text{excl} ==> \text{Cls ex}^{2}\,\text{excl}
(Dem., the line citing *84·13 and *85·55; the same)

400. *88·46, p. 568, images/6480.svg
\hat{x}\hat{\alpha}{x\in \text{ᗡ}ʻR.\alpha=\overrightarrow{R}ʻx\cup \iotaʻx}.\supset:\\
{x\in \text{ᗡ}ʻR.\alpha=\overrightarrow{R}ʻx\cup \iotaʻx} ==> \{x\in \text{ᗡ}ʻR.\alpha=\overrightarrow{R}ʻx\cup \iotaʻx\}
(1st line of Dem.; the print has curly brackets here; unescaped, they do not show)

401. *88·46, p. 568, images/6480.svg
\hat{x}\hat{\alpha}{x\in \text{ᗡ}ʻR.\alpha=\overrightarrow{R}ʻx\cup \iotaʻx}\in {\in}
{x\in \text{ᗡ}ʻR.\alpha=\overrightarrow{R}ʻx\cup \iotaʻx} ==> \{x\in \text{ᗡ}ʻR.\alpha=\overrightarrow{R}ʻx\cup \iotaʻx\}
(the line of Dem. citing *88·45; the same)

402. *90·163, p. 580, images/6639.svg
\text{*37·301.·32·19.*90·16}
·32·19 ==> *32·19
(the reference; the ebook has a raised point for the star, so that the number would be *37·32)

403. *91·23, p. 589, images/6762.svg
\vdash. \text{*91·2.(*91·04)}.
*91·2. ==> *91·22.
(1st line of Dem., the reference)

404. *91·241, p. 589, images/6768.svg
for \(\hat{S}{(Q\mid S)R_{\text{ts}}(Q\mid P)},\)
{(Q\mid S)R_{\text{ts}}(Q\mid P)} ==> \{(Q\mid S)R_{\text{ts}}(Q\mid P)\}
(the remark after Dem.; the print has curly brackets here; unescaped, they do not show)

405. *91·271, p. 591, images/6785.svg
\text{(1).(2).*91·17}\, \frac{\text{D}ʻS\subset \text{D}ʻR
*91·17} ==> *91·171}
(last line of Dem., the reference; *91·17 is about Potid, *91·171 about Pot)

406. *91·514, p. 595, images/6843.svg
(\dot{s}ʻ\mid Rʻʻ\text{Potid}ʻR\\
(\dot{s} ==> \dot{s}
(2nd line of Dem.; the print has no bracket there)

407. *91·514, p. 595, images/6843.svg
[\text{(*91·05}] &\unicode{x2abd}R_{\text{po}}
(*91·05} ==> (*91·05)}
(last line of Dem.; the bracket is not closed)

408. *91·6, p. 598, images/6874.svg
S\in \text{Pot}ʻR.\supset_{S}\mid Q\in \text{Pot}ʻR &\qquad \text{(2)}
\supset_{S}\mid Q ==> \supset_{S}.S\mid Q
(line (2) of Dem.; the S before the stroke is lost)

409. *92·191, p. 605, images/6961.svg
\text{ᗡ}ʻR.P\mid Q &\in \text{Potid}ʻR.\supset:\\
P\mid Q & ==> P,\,Q &
(the hypothesis. With the stroke the proposition is false)

410. *93·27, p. 613, images/7048.svg
x\in CʻP.\supset\colon\ldotp x~\in sʻ\text{gen}ʻP
x~\in ==> x{\sim}\in
(the line of Dem. citing (1) and (2); in TeX a bare ~ is a space, so the ∼ is not seen)

411. *93·32, p. 614, images/7060.svg
&\vdash\vdash\colon\ldotp P\in 1\rightarrow \text{Cls}.\supset:\alpha\in \text{gen}
\vdash\vdash ==> \vdash
(the statement; the sign ⊢ is there twice)

412. *93·33, p. 614, images/7061.svg
&\vdash\vdash:P\in 1\rightarrow \text{Cls}.\alpha\in \text{gen}
\vdash\vdash ==> \vdash
(the statement; the same)

413. *93·4, p. 615, images/7071.svg
\supset.\exists !\overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻT\)</p>
_{p} ==> _{P}
(the statement, the subscript of min; the print has P, the relation of the hypothesis)

414. *93·4, p. 615, images/7072.svg
\exists ! \overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻ(I\upharpoonright  CʻP)
_{p} ==> _{P}
(line (1) of Dem.; the same)

415. *93·4, p. 615, images/7072.svg
\text{*93·113 .*33*181}
*33*181 ==> *33·181
(2nd line of Dem., the reference; a star for the raised point)

416. *93·4, p. 615, images/7072.svg
&\supset : \overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻT \subset
_{p} ==> _{P}
(2nd line of Dem., the subscript of min)

417. *93·4, p. 615, images/7072.svg
\exists ! \overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻT .\supset.\exists ! \breve{P}ʻʻ\overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻT.
\overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻT .\supset.\exists ! \breve{P}ʻʻ\overrightarrow{\text{min}}_{p} ==> \overrightarrow{\text{min}}_{P}ʻ\text{ᗡ}ʻT .\supset.\exists ! \breve{P}ʻʻ\overrightarrow{\text{min}}_{P}
(3rd line of Dem.; the same, twice)

418. *93·4, p. 615, images/7072.svg
\exists !\overrightarrow{\text{min}}_{p}ʻ\text{ᗡ}ʻ (T \mid  P)
_{p} ==> _{P}
(line (2) of Dem.; the same)

419. Summary of *94, p. 619, images/7121.svg
\(\text{ᗡ}ʻS \text{ sm } \text{D}ʻS\)
\text{D}ʻS ==> \text{D}ʻR
(the paragraph on the Schröder-Bernstein theorem; the step that follows needs D‘R)

420. *95·44, p. 633, images/7263.svg
\vdash.\text{(3)}.&\supset\colon\ldotp \text{Hp}.\text{Hp(1)}
\supset\colon\ldotp ==> \supset\vdash\colon\ldotp
(line (4) of Dem.; the second ⊢ is lost)

421. Summary of *96, p. 638, images/7311.svg
\text{Put} \quad (I_{R}ʻx =
(I_{R} ==> I_{R}
(a bracket that the print does not have)

422. Summary of *96, p. 638, images/7312.svg
ʻx \cup \hat{z}\{{\sim}(z R_{\text{po}} z)\}
\cup ==> \cap
(the definition of J_R‘x. With ∪ it is not the class of *96·02)

423. Summary of *96, p. 638, images/7315.svg
J_{R}ʻx \supset pʻ\overrightarrow{R}_{\text{po}}ʻʻI_{R}ʻx
\supset ==> \subset
(the display after "provided"; the converse inclusion is false)

424. Summary of *96, p. 639, images/7342.svg
(in which case \(J_{R}ʻx={po})\)
{po} ==> \Lambda
(the remark on *96·453)

425. *96·15, p. 642, images/7373.svg
\text{ᗡ}ʻ{(\overleftarrow{R}_{\unicode{x2217}}ʻx)\upharpoonleft R}=\overleftarrow{R}_{\text{po}}ʻx\)</p>
{(\overleftarrow{R}_{\unicode{x2217}}ʻx)\upharpoonleft R} ==> \{(\overleftarrow{R}_{\unicode{x2217}}ʻx)\upharpoonleft R\}
(the statement, 2nd part; the print has curly brackets here; unescaped, they do not show)

426. *96·25, p. 644, images/7401.svg
xBR.\supset.~(zR_{\text{po}}x)
~( ==> {\sim}(
(line (3) of Dem.; a bare ~ is a space, so the ∼ is not seen)

427. *96·48, p. 651, images/7468.svg
\vdash.\text{(5).(6)}.&\supset\colon\ldotp \text{Hp}.\supset:w=
\supset\colon\ldotp ==> \supset\vdash\colon\ldotp
(line (7) of Dem.; the second ⊢ is lost)

428. *96·51, p. 653, images/7485.svg
x\in {\sim}\overrightarrow{B}ʻR.\supset.\alpha\cap
\in {\sim}\overrightarrow ==> \in \overrightarrow
(line (2) of Dem.; the print has no ∼ there)

429. Remark after *96·52, p. 653, HTML text (no image)
<p>The proposition is used in *122·23.</p>
The ==> This
(a word)

430. *97·31, p. 660, images/7565.svg
\text{D}ʻ{(\overrightarrow{B}ʻR)\upharpoonleft \text{Cnv}ʻ\overleftarrow{R}_{\unicode{x2217}}}=\overrightarrow{B}ʻR
{(\overrightarrow{B}ʻR)\upharpoonleft \text{Cnv}ʻ\overleftarrow{R}_{\unicode{x2217}}} ==> \{(\overrightarrow{B}ʻR)\upharpoonleft \text{Cnv}ʻ\overleftarrow{R}_{\unicode{x2217}}\}
(line (3) of Dem.; the print has curly brackets here; unescaped, they do not show)

431. *97·35, p. 661, images/7572.svg
&\text{Cnv}ʻ{(\overleftarrow{R}_{\unicode{x2217}}\upharpoonright
ʻ{( ==> ʻ\{(
(the statement, the first bracket of a pair, to be applied together with the next entry; the print has curly brackets here; unescaped, they do not show)

432. *97·35, p. 661, images/7572.svg
\overrightarrow{B}ʻR)\mid T}\in {\in}_{\Delta}ʻ
T} ==> T\}
(the statement, the second bracket of the same pair)

433. *97·41, p. 663, images/7587.svg
1.x\in {\sim}\overrightarrow{B}ʻR.T\in
\in {\sim}\overrightarrow ==> \in \overrightarrow
(the statement; the print has no ∼ there)

434. *97·43, p. 663, images/7591.svg
\supset:(\exists S).S\in \text{Potid}ʻR.\breve{S}ʻx
Potid ==> Pot
(3rd line of Dem.)
```

| Entries | 1910 print, page and scan image | Second edition, page |
|---|---|---|
| 329 | p. 141 (DjVu page 163) | p. 136 |
| 330 | p. 158 (DjVu page 180) | p. 152 |
| 331 | p. 159 (DjVu page 181) | p. 153 |
| 332 | p. 187 (DjVu page 209) | p. 178 |
| 333 | p. 187 (DjVu page 209) | p. 179 |
| 334 | p. 188 (DjVu page 210) | p. 179 |
| 335 | p. 213 (DjVu page 235) | p. 201 |
| 336, 337 | p. 218 (DjVu page 240) | p. 206 |
| 338 to 340 | p. 230 (DjVu page 252) | p. 217 |
| 341 | p. 231 (DjVu page 253) | p. 217 |
| 342, 343 | p. 231 (DjVu page 253) | p. 218 |
| 344 | p. 232 (DjVu page 254) | p. 219 |
| 345 | p. 235 (DjVu page 257) | p. 221 |
| 346 to 349 | p. 235 (DjVu page 257) | p. 222 |
| 350 to 353 | p. 237 (DjVu page 259) | p. 223 |
| 354 | p. 238 (DjVu page 260) | p. 225 |
| 355 | p. 240 (DjVu page 262) | p. 226 |
| 356 | p. 520 (DjVu page 542) | p. 496 |
| 357 | p. 523 (DjVu page 545) | p. 500 |
| 358 | p. 525 (DjVu page 547) | p. 501 |
| 359 | p. 528 (DjVu page 550) | p. 505 |
| 360 | p. 532 (DjVu page 554) | p. 509 |
| 361 | p. 534 (DjVu page 556) | p. 510 |
| 362 | p. 534 (DjVu page 556) | p. 511 |
| 363, 364 | p. 539 (DjVu page 561) | p. 515 |
| 365 | p. 539 (DjVu page 561) | p. 516 |
| 366 | p. 546 (DjVu page 568) | p. 522 |
| 367 to 369 | p. 546 (DjVu page 568) | p. 523 |
| 370 | p. 547 (DjVu page 569) | p. 523 |
| 371 | p. 551 (DjVu page 573) | p. 526 |
| 372 | p. 551 (DjVu page 573) | p. 527 |
| 373 | p. 553 (DjVu page 575) | p. 529 |
| 374 | p. 554 (DjVu page 576) | p. 530 |
| 375 | p. 555 (DjVu page 577) | p. 530 |
| 376 | p. 556 (DjVu page 578) | p. 531 |
| 377 | p. 557 (DjVu page 579) | p. 532 |
| 378 to 387 | p. 560 (DjVu page 582) | p. 535 |
| 388 to 390 | p. 561 (DjVu page 583) | p. 536 |
| 391 | p. 563 (DjVu page 585) | p. 537 |
| 392 to 397 | p. 564 (DjVu page 586) | p. 539 |
| 398 | p. 565 (DjVu page 587) | p. 539 |
| 399 | p. 565 (DjVu page 587) | p. 540 |
| 400, 401 | p. 568 (DjVu page 590) | p. 542 |
| 402 | p. 580 (DjVu page 602) | p. 552 |
| 403 | p. 589 (DjVu page 611) | p. 561 |
| 404 | p. 589 (DjVu page 611) | p. 562 |
| 405 | p. 591 (DjVu page 613) | p. 563 |
| 406, 407 | p. 595 (DjVu page 617) | p. 568 |
| 408 | p. 598 (DjVu page 620) | p. 570 |
| 409 | p. 605 (DjVu page 627) | p. 576 |
| 410 | p. 613 (DjVu page 635) | p. 584 |
| 411, 412 | p. 614 (DjVu page 636) | p. 585 |
| 413 to 418 | p. 615 (DjVu page 637) | p. 586 |
| 419 | p. 619 (DjVu page 641) | p. 590 |
| 420 | p. 633 (DjVu page 655) | p. 602 |
| 421 to 423 | p. 638 (DjVu page 660) | p. 607 |
| 424 | p. 639 (DjVu page 661) | p. 609 |
| 425 | p. 642 (DjVu page 664) | p. 611 |
| 426 | p. 644 (DjVu page 666) | p. 613 |
| 427 | p. 651 (DjVu page 673) | p. 620 |
| 428, 429 | p. 653 (DjVu page 675) | p. 622 |
| 430 | p. 660 (DjVu page 682) | p. 629 |
| 431, 432 | p. 661 (DjVu page 683) | p. 629 |
| 433, 434 | p. 663 (DjVu page 685) | p. 631 |

Fifty-one of these 106 places are also among the 215 body rows (33 of entries 329 to 401 and 18 of entries 402 to
434), and seven (entries 370, 375, 409, 411 to 413 and 433) are among the 47 tier-2 rows, so they do not add to those
counts in [docs/STATUS.md](../../docs/STATUS.md#volume-i-1910-print-gutenberg-78050). The human check's sample
included four of the 106 places, those of entries 342, 374, 403 and 423; no individual answers are published for them.
As entries, all 106 are awaiting human check. Entries 346 to 349 correct the last four lines of the demonstration of
✱24·431. The statement has the same letter in the ebook. It is draft entry 15, which the human check could not confirm
and which is [held](../vol1.md#3-not-in-the-revised-or-final-report-6-entries), so it is not repeated here. In the 13
entries 366 to 370 and 392 to 399 the ebook leaves out the "ex" of "Cls ex² excl", as at entries 88 to 91 and others
of [the report](../vol1.md#2-the-final-report-107-entries).

### Known and not entries here

- **✱40·24 and the statement of ✱40·61.** Entry 134 corrects the bar over R in the demonstration of ✱40·61, and the
  statement has the same bar. In ✱40·24 the print has an s in the last member that the ebook does not have. ✱40·24 is
  draft entry 48 and the statement of ✱40·61 is draft entry 55. In the human check both were shown at
  [another place](../../docs/HUMAN_REVIEW.md#items-shown-at-another-place), so they are
  [held there](../vol1.md#3-not-in-the-revised-or-final-report-6-entries) and are not repeated here.
- **✱25·37, p. 242: the dots after ⊢.** The print has four and the ebook three. It is draft entry 20, which was
  removed from the report after the reviewer had been shown ✱25·39 instead.
- **✱50·72, p. 355.** The ebook has the double bar ‖ after the first R, where the second edition (p. 339) has the
  single bar |. In the scan of the 1910 print only a trace of the sign is left. It is draft entry 57, which the human
  check could not confirm and which is [held](../vol1.md#3-not-in-the-revised-or-final-report-6-entries).
- **✱50·74, p. 355, the first line of *Dem.*, in the calculation numbered (1).** The ebook has "(R | I)" with a single
  bar, where the second edition (p. 339) has the double bar ‖, as the statement has. In the scan of the 1910 print one
  broken bar can be seen there, and only specks where a second one would be.
- **✱72·26, p. 468: a row that is no difference.** One of the 215 body rows reads ✱62·52 in the demonstration, where
  the ebook has ✱62·32. The digit is damaged in the scan of the 1910 print, but what is left is a 3. The second edition
  (p. 446) has ✱62·32, and the step needs it.
- **✱73·14, p. 479: a dot-only row that is no difference.** One of the 74 rows of the body that differ only in dots
  reads two dots after "≡" in the line of the demonstration that cites ✱4·73, where the ebook has one. The scan of the
  1910 print has one dot with a speck beside it, and the second edition (p. 458) has one dot.
- **✱94·63, line (1).** The ebook has nothing between R and S with the subscript "po", where the second edition has
  the sign | for the relative product. In the scan of the 1910 print there is only a faint trace of that sign.
- **✱82·43, p. 529, line (2).** The ebook has nothing before "(λ ↿ Q̆)“P_Δ‘λ", where the second edition (p. 506, in the
  1963 impression) has the sign |, which the line needs. In the scan of the 1910 print there is a gap with a faint trace.
- **✱88·12 and ✱88·14, p. 563.** The ebook appends the same extra line to both demonstrations, "⊢ . (1) . ✱88·2 . ⊃ ⊢ .
  Prop". The print has that line only at the end of ✱88·22. Both places are among the 215 body rows. They are no entries
  because the form used here changes something inside one line, and the same line stands three times in the file.
- **Three slips of the 1910 print that the ebook puts right.** In the demonstration of ✱54·41 (p. 378) the print cites
  "11·11·35" without a star, in that of ✱54·441 (p. 379) it leaves out the bracket after "[✱13·15", and after ✱73·71
  (p. 486) it cites "73·701·04" without a star. The ebook has the stars and the bracket. A change to the print's reading
  would bring the slips back, so none of the three is an entry. The first and the third are among the 215 body rows.
- **A link that leads to another proposition.** In the remark after ✱72·341 (p. 469) the ebook has the number ✱40·38, as
  the print has, but its link leads to ✱40·37. The text agrees with the print, so this is not an entry.
- **Dots of scope, punctuation commas, full stops, typeface and layout.** Differences in these alone are not entries. (The
  two commas under a sign, as at entry 135, are part of the sign.) The entries
  cover differences in mathematical signs and letters, in brackets, in the numbers of propositions and of lines
  (329 and 357), in the stars of references, and in words (among the transcription differences, so far "Notice" for
  "Note" at entry 297, the missing "a" of entry 274, "leads" for "lead" at entry 365, "The" for "This" at entry 429 and
  the second "Df" of entry 341), and also
  the stray "&" of entry 216; some known differences of these kinds are still to be entered. A star missing before a bold proposition number is left out here, although entry 2 of
  the report corrected one, at ✱1·5. A star that stands for the raised point inside a number is an entry (259 and 271 in
  bold numbers), a full stop that stands for it is not. Examples of what is left out:
  - Stars of bold numbers: the ebook lacks the star before seven bold proposition numbers on p. 349.
  - Dots. In line (1) of the demonstration of ✱33·47 (p. 268) the print has a dot after ⊃ that the ebook lacks. In the
    line of entry 129 the print has a dot after the reference to ✱22·33; it has a dot after "(x)" in
    ✱50·24 (pp. 350 and 351); and in line (3) of the demonstration of ✱52·601 (p. 367) it has three dots, not four, after
    "Hp . ⊃". In ✱55·53 (p. 392) the print has a full stop where the ebook has a raised point before the reference to
    ✱50·24, and in the first reference to ✱41·11 in ✱41·6 (p. 335) it has a full stop where the ebook has a full stop
    and a raised
    point. In the first line of the demonstration of ✱56·17 (p. 399) the print has a dot after ⊢ that the ebook lacks.
    On p. 432 the ebook has two raised points that the print does not have: after the reference to ✱63·41·39 in the
    demonstration of ✱64·32, and before the "(1)" in that of ✱64·33. In the demonstration of ✱72·4 (p. 469) the
    ebook has a dot after "≡", in the line citing ✱22·33, that the print does not have. In
    ✱80·291 (p. 508) it has three dots after ⊢, not two, and in line (2) of the demonstration of ✱80·511 (p. 511) a dot
    after "(1)" that the print does not have. In the second line of the demonstration of ✱20·63 (p. 207) the ebook has a
    dot before ∨ that the print does not have, and in the demonstration of ✱14·23 and the remark after it (p. 191) it
    lacks the dot between the two factors.
  - Raised points in numbers. The print has a raised point where the ebook has a full stop in the bold number of ✱54·41
    (p. 378), in the reference to ✱13·12 in ✱54·43 (p. 379), in the reference to ✱56·1 in the last line of the
    demonstration of ✱56·27 (p. 400), in five bold numbers of the Summary of ✱62 (p. 414), in the fifteen bold numbers
    from ✱64·01 to ✱64·12 (p. 430), in the references to ✱64·1 and ✱63·16 in ✱64·11 (p. 430), in the reference to
    ✱71·23 in the demonstration of ✱71·233 (p. 452), in the bold number of ✱71·28 (p. 454), in the references to
    ✱71·166 in the demonstration of ✱71·57 (p. 459) and to ✱50·2 in that of ✱72·17 (p. 465), in the bold number of ✱74·15
    (p. 491), and in the references to ✱37·1 in the demonstration of ✱74·52 (p. 494) and to ✱80·14 in that of ✱80·34
    (p. 509).
  - Typeface. The ebook has an italic D in ✱37·23 (p. 299) and an italic E in "E!" in the demonstrations of ✱37·601 and
    ✱37·61 (p. 306) and of ✱37·67 (p. 308). It has an upright y in "where y is any member of β" (p. 383) and in "for
    the argument y" (p. 437),
    an upright a in "the presence of a" (p. 421), an italic V in ✱55·21 (p. 386) and under the dot in the Summary of ✱65
    (p. 434), an italic D, twice, in the first line of the demonstration of ✱56·19 (p. 399), and an upright "Dem." in
    ✱65·3 (p. 436). On p. 414 it has two forms of the sign of membership, ∈ and ϵ, where the print has one. It has an
    italic "sg" in the line of entry 262 (p. 443), an upright C in ✱70·57 (p. 444), an italic V in line (1) of the
    demonstration of ✱70·6 (p. 444), an upright s in "Similarly s in ✱72·161" (p. 464) and an italic D in ✱72·931
    (p. 475), twice in the demonstration of ✱73·13 (p. 479), in ✱73·131 (p. 479), in ✱73·231 (p. 480), once on p. 503, twice in
    the demonstration of ✱82·43 (p. 529), in ✱83·81 (p. 539) and three times in the demonstration of ✱85·81 (p. 560),
    and an italic Cl in ✱74·131 (p. 491). The number of ✱71·341 (p. 455) is not bold.
  - Layout. The ebook has fraction bars in the series for the sine (p. 437), where the print has oblique strokes. In
    the table of three definitions on p. 312 it lacks the ditto marks of the second line. Its markers for pp. 247, 262, 268,
    299, 307, 310, 384, 385, 391, 393, 400, 411, 418, 420, 422, 423, 425, 430, 436, 449, 455, 461, 463, 464, 465, 468,
    479, 489, 503, 507 and 535 stand before text that the print has on the page before, and it has no marker for p. 487.

This list is not complete. Not all the propositions named on this page were compared with the print line by line, and
other differences in Volume I are known that are not entries yet.

## Left out: the erratum for ✱14·111

This published correction is not in the ebook and is not proposed here, because its wording can be read in two ways,
and the second edition took it in the way that does not give the formula the proof needs. The last line of the
demonstration of ✱14·111 (p. 184, images/1652.svg) has "x = c" twice in the 1910 print and in the ebook:

`(∃b, c) : φx . ≡ₓ . x = c : ψx . ≡ₓ . x = c : f(b, c)`

The "Additional Errata to Volume I" in Vol. II say, "p. 184, last line of *Dem.* of ✱14·111, for second 'x = c' read
'x = b.'" The second edition (p. 176, read in both scans) does that, and prints "x = c" for φ and "x = b" for ψ. The
statement of ✱14·111 has them the other way round, "x = b" for φ and "x = c" for ψ, and so does the line of the
demonstration just before. To agree with them it is the first "x = c" of the last line that has to become "x = b".

The demonstration has "x = c" three times: once in the line before the last, and twice in the last line. Counted from the
beginning of the demonstration, the second is the first of the last line, and the erratum is right. Counted within the
last line, it is the other one. The second edition changed that one, so its last line is still wrong.

What the line needs is not in doubt: "x = b" for φ, as in the statement. The correction is left out because the erratum's
words, as the second edition took them, change the other place.

## Applying them

[`changes.diff`](changes.diff) is made against [the corrected file that was sent](../vol1-corrected-source/78050-src.htm).
From the root of this repository, this writes a copy with all 434 entries applied:

```sh
patch -o 78050-src-with-additions.htm errata/vol1-corrected-source/78050-src.htm errata/vol1-additions/changes.diff
```

[`scripts/apply_report_to_source.py`](../../scripts/apply_report_to_source.py), run with `--with-additions` on
Project Gutenberg's original 78050-src.htm, gives the same 2,349,501 bytes, with sha256
`9636529b27e2164cae212df0b8d27de5c853da72c6f341f69f3efe1e2ced46fb`. That copy is not kept in this repository. None of
the 324 lines is among the 107 the report changes, so the two diffs can be applied in either order. The numbered
entries cannot: after entry 230 the context line of the report's entry 71 stands in the file twice, so the report's
entries come first.
