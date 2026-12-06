# The Sedgeborough World: A Novel — A. Farebrother (1872)

IA: `sedgeboroughworl01fare` (Vol. I, 296 prepared leaves) and `sedgeboroughworl02fare` (Vol. II, 308 prepared leaves) — University of Illinois Urbana-Champaign, 500 ppi (604 leaves total).
Eligibility: re-checked 2026-12-06: original English novel published in 1872 (London: Samuel Tinsley, 34, Southampton St., Strand, 2 vols.; volume order confirmed on title pages: `sedgeboroughworl01fare` = Vol. I, `sedgeboroughworl02fare` = Vol. II). Complete 500 ppi UIUC scans on IA (`_jp2.zip` present for both). Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, or quoted-phrase search; no post-1914 real print edition (only 1872 Samuel Tinsley edition and POD scan reprints).

## Status
Stage reached: Stage 4 complete (ready for publish: judge applied, magnified scan crops verified, book.json finalized, full-volume worddiff clean, preflight PASS, HTML preview verified) | Next step: Publish (`tools/publish.py sedgeborough-world-farebrother` and `tools/carousel.py add sedgeborough-world-farebrother --kind title`)

## Page map
- **Volume I (`p0000`–`p0295`, 296 leaves):**
  - `p0000`–`p0006`: platen (`Delete`), plain dark cloth front cover, UIUC bookplate (`823 F223s v.1`), IA digitization notice, blank flyleaves.
  - `p0007`–`p0008`: Vol. I half-title (`THE SEDGEBOROUGH WORLD. / VOL. I.`) & blank verso.
  - `p0009`–`p0010`: Vol. I title page (with Samuel Tinsley publisher emblem `p0009-1`) & blank verso.
  - `p0011`–`p0012`: Dedication (`I Dedicate…`) & blank verso.
  - `p0013`–`p0216`: **Book First**, pp. `[1]`–`204`: Ch. I (`p0013`), Ch. II (`p0031`, p. 19), Ch. III (`p0055`, p. 43), Ch. IV (`p0070`, p. 58), Ch. IV [printed misprint for V] (`p0097`, p. 85), Ch. VI (`p0115`, p. 103), Ch. VII (`p0126`, p. 114), Ch. VIII (`p0140`, p. 128), Ch. IX (`p0151`, p. 139), Ch. X (`p0162`, p. 150), Ch. XI (`p0191`, p. 179), Ch. XII (`p0203`, p. 191), ending `END OF BOOK FIRST.` on `p0216` (p. 204).
  - `p0217`–`p0218`: **Book Second** half-title (`BOOK SECOND.` + E. D. Cross epigraph) & blank verso (pp. `[205]`–`[206]`).
  - `p0219`–`p0281`: **Book Second** (in Vol. I), pp. `[207]`–`269`: Ch. I (`p0219`, p. `[207]`), Ch. II (`p0239`, p. 227), Ch. III (`p0257`, p. 245), Ch. IV (`p0269`, p. 257), ending `END OF VOL I.` + printer’s imprint (`PRINTED BY E. J. FRANCIS, TOOK’S COURT, CHANCERY LANE, E.C.`) on `p0281` (p. 269).
  - `p0282`: blank verso of p. 269.
  - `p0283`–`p0284`: Samuel Tinsley publisher’s advertisements (`MR. SAMUEL TINSLEY’S NEW AND POPULAR NOVELS.` and `PUTTYPUT’S PROTÉGÉE`).
  - `p0285`–`p0295`: rear blank endpapers, back cover (`p0290`), platen (`Delete`, `p0291`), colour/white cards (`p0292`–`p0295`).
- **Volume II (`p1000`–`p1307`, 308 leaves):**
  - `p1000`–`p1004`: colour card, plain dark cloth front cover, pastedown (W. H. Smith & Son’s Subscription Library label + UIUC call number `823 F223s v.2`), blank flyleaves.
  - `p1005`–`p1006`: Vol. II half-title (`THE SEDGEBOROUGH WORLD. / VOL. II.`) & blank verso.
  - `p1007`–`p1008`: Vol. II title page (with Samuel Tinsley publisher emblem `p1007-1`) & blank verso.
  - `p1009`–`p1161`: **Book Second** (continued in Vol. II), pp. `[1]`–`153`: Ch. V (`p1009`, p. `[1]`), Ch. VI (`p1027`, p. 19), Ch. VII (`p1069`, p. 61), Ch. VIII (`p1090`, p. 82), Ch. IX (`p1110`, p. 102), Ch. X (`p1142`, p. 134), ending `END OF BOOK SECOND.` on `p1161` (p. 153).
  - `p1162`: blank verso (`[154]`).
  - `p1163`–`p1164`: **Book Third** half-title (`BOOK THIRD.` + E. D. Cross epigraph) & blank verso (`[155]`–`[156]`).
  - `p1165`–`p1301`: **Book Third** & **Conclusion**, pp. `[157]`–`293`: Ch. I (`p1165`, p. `[157]`), Ch. II (`p1189`, p. 181), Ch. III (`p1211`, p. 203), Ch. IV (`p1249`, p. 241), Ch. V (`p1285`, p. 277), `CONCLUSION.` (`p1296`, p. 288), ending `THE END.` + printer’s imprint on `p1301` (p. 293).
  - `p1302`–`p1307`: rear blank endpapers, back cover (`p1306`), colour card (`p1307`).
- **Scan check:** All 16 contact sheets (`sheet-01.jpg`–`sheet-16.jpg`), adaptive pixel-extent height/width scan across all 558 body leaves (only 12 expected short chapter-end/opening/half-title/blank leaves), and 20 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0055`, `p0097`, `p0110`, `p0194`, `p0216`, `p0217`, `p0281`, `p0282`, `p0283`, `p0284`, `p1005`, `p1007`, `p1009`, `p1090`, `p1163`, `p1222`, `p1296`, `p1301`) checked 2026-12-06; `p1222` confirmed cleanly printed as p. `214` (continuous pp. 212–216); problems: none.

## Decisions
- Transcribing `p0007`–`p0284` and `p1005`–`p1301` (575 leaves total; 278 in Vol. I + 297 in Vol. II).
- Cover image: Vol. I title page (`p0009`, since the library cloth binding has no readable title) cropped as `images/cover.jpg` (606×1000); Samuel Tinsley publisher emblem cropped in greyscale from `p0009` and `p1007` as `images/p0009-1.jpg` (513×600) and `images/p1007-1.jpg` (508×600); all 3 visually verified (`view_file`).
- Multi-volume & three-book structure in `book.json`: `parts` inserts `"Volume I: Book First"` before `p0013` and `"Volume II: Book Second (continued)"` before `p1009`, alongside printed part half-titles `"Book Second"` (`p0217`) and `"Book Third"` (`p1163`), giving clean chapter nesting across all 34 reading divisions (37 total divisions; Vol. I half-title `p0007`, Vol. I advertisements `p0283`–`p0284`, and Vol. II front matter `p1005`–`p1008` in JSON only). `ornaments`: `["p0009-1", "p1007-1"]`.
- Stage 4 magnified scan-crop verification (`crop_spot.py` / full-page scans):
  - All 3 `judge/report.txt` items checked: overturned blind judge on `p0145` (`fact, and therefore` — comma with paper speck above, not `;`) and `p1170` (`countenance` — crisp `a`, not `countenence`); confirmed `p1289` (`danger; let loose` — crisp `;`). Also confirmed `p0128` (`ploughed fields study the`), `p1172` (`countenance`), `p1182` (`no mines.”`), `p0054`, `p1024`, `p0152`, `p1257`.
  - All 3 unjudged `[[cont]]` additions (`p0152`, `p1134`, `p1257`) confirmed flush-left on scans; all 4 unjudged inline-markup edits checked: reverted Flash’s hallucinated italics on `p0079` (`“How is it, Peter?”` is roman), confirmed Flash’s removal of italics on `p0220` (`brusquerie`), `p1182` (`young`), and `p1270` (`patriarch`); all 6 Flash paragraph-break adjustments (`p0084`, `p0172`, `p1089`, `p1258`, `p1276`, `p1280`) confirmed on scans.
  - Other scan-crop transcription fixes: `p0063` (`sympathy, of which` — broken-tailed comma, not period), `p1174` (`very` — faint paper speck over `e`, not `véry`), `p1281` (`deep` — ink speck over `e`, not `déep`).
  - 19 unmistakable printed printer’s errors visually verified on magnified crops and marked `[[corr printed|corrected]]`: `p0034` (`aftenoon`→`afternoon`), `p0097` (`# Chapter [[corr IV|V]].`), `p0125` (`hereplied`→`he replied`, genuinely fused in print), `p0144` (`given given`→`given`), `p0190` (`trium phant`→`triumphant`, dropped line-end hyphen), `p0195` (`am`→`I am`, dropped `I` at line end), `p0197` (`Alymer`→`Aylmer`), `p0198` (`tre`→`tire`, `tars.`→`Mrs.`, `Mlks`→`talks` — pied sorts at left margin with period pencil correction in the UIUC copy), `p0200` (`do mean`→`do you mean`), `p0203` (`consumption.`→`consumption,`), `p0233` (`laten`→`latent`), `p0266` (`quiet`→`quite`, caught during letter spot-read), `p0271` (`worldy`→`worldly`), `p1022` (`Saturday`→`“Saturday`), `p1027` (`Bened icktoo`→`Benedick too`), `p1079` (`globe.`→`globe,`), `p1122` (`affected.”`→`affected.`).
  - Intentional forms confirmed on scans and kept unmarked: `p0049` (`fariety`, mock-Irish dialect), `p0068` (`Händeln`, explicitly discussed on `p0069`), `p0281` (`END OF VOL I.`), `p1171` (`coverin’`), `p1182` (`no mines.`), `p1211` (`weft`), `p1249` (Goethe German epigraph `Yüngling`, `de`, `quilt`, `Göthe`). None of the 5 unresolved page-break hyphen joins (`shortcomings`, `mercenary`, `malcontents`, `Scriptures`, `considerably`) require `keep_hyphens`.
  - Full-volume `worddiff.py` against IA `_djvu.txt`: Vol. I (`p0`: djvu=40272, ours=39048, 15 flags — all bookplate/headers/signatures), Vol. II (`p1`: djvu=44273, ours=43034, 22 flags — all bookplate/headers/signatures); **0 dropped lines or sentences**.
  - Spot-read front matter (`p0009`, `p0011`, `p1007`), Book half-titles (`p0217`, `p1163`), blockquotes (`p0031`, `p0070`, `p0151`, `p1027`), foreign passages (`p0068`, `p0069`, `p0231`, `p0258`, `p0269`, `p1239`, `p1249`), and letters (`p0216`, `p0266`, `p1173`, `p1287`) against scans.
  - Built HTML preview to `/tmp/novels/sedgeborough-world-farebrother/html-preview` and verified title page (`figure.ornament`), TOC nesting (`Volume I: Book First`, `Book Second`, `Volume II: Book Second (continued)`, `Book Third`), Chapter openings, `Printer’s errors corrected` table, IA links for both volumes, `site.js` / `pbtoggle` controls, and 0 leaked markup.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (IA fetch, prep, Drive cache, crops) | 2026-12-06 | — | 604 leaves (575 to transcribe) | UIUC 500 ppi Vol. I (`sedgeboroughworl01fare`, 296) + Vol. II (`sedgeboroughworl02fare`, 308); `cover.jpg`, `p0009-1.jpg`, `p1007-1.jpg` |
| Stage 2 (Draft) | 2026-12-06 | `pro` (+ `ocr_fallback.py`) | 575 leaves (32 direct + 543 fallback) | 543 leaves (`p0032`–`p0057`, `p0059`–`p0217`, `p0219`–`p0281`, `p0283`–`p0284`, `p1005`, `p1007`, `p1009`–`p1161`, `p1163`, `p1165`–`p1301`) drafted via local Tesseract + Gemini Pro line-by-line corrections against scans after recitation blocks |
| Stage 3 (Verify + Judge) | 2026-12-06 | `flash` / `pro` | 575 leaves | Flash proposed 29 edits (`0` unapplied); 14 spots on 10 pp judged blindly by Pro (`11` Flash, `3` Pro; 3 flagged in `judge/report.txt`) |
| Stage 4 (Crops, structure, worddiff, preflight, HTML preview) | 2026-12-06 | `pro` (`w-sedge2`) | 575 leaves | Crop checks overturned 2 judge calls (`p0145`, `p1170`) and 1 Flash italic (`p0079`), fixed 3 scan-speck/comma reads (`p0063`, `p1174`, `p1281`), marked 19 verified `[[corr]]` errors; `worddiff.py` 0 dropped lines; `preflight.py` PASS (`0` to fix, `0` waived, `epubcheck` 0/0/0, ODT OK); HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: sedgeborough-world-farebrother v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, quote-balance 1, accents 2, rare-forms 2, serial-commas 9, missing-stop 1 — tools@21203a06 2026-12-06` | Pending periodic corpus audit | 2-vol combined edition (34 reading divisions, 81,364 reading words / 81,824 total JSON words, 19 `[[corr]]`); ready for publish |
