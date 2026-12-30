# The Generous Guardian: Or, The History of Horatio Saville, Esq., and Miss Louisa C**** — Anonymous (1767)

IA: `bim_eighteenth-century_the-generous-guardianbo_1767_1` (Vol. I, 262 leaves, 800 ppi) + `bim_eighteenth-century_the-generous-guardianbo_1767_2` (Vol. II, 206 leaves, 800 ppi) = 468 leaves total (Internet Archive / Eighteenth Century Collections microfilm).
Eligibility: re-checked 2026-12-08 (`data/queue.json`): original English novel published in 1767 (London: Printed for T. Vernor and J. Chater, at their Circulating Library, on Ludgate-Hill; 2 vols., first ed.); complete readable 800 ppi `_jp2.zip` scans for both volumes; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, or Online Books Page; no post-1914 non-POD print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 5 complete — published as v1 (106th novel) | Next step: done.

## Page map
- **Volume I (`p0000`–`p0261`, 262 leaves):**
  - `p0000` Title page (`VOLUME THE FIRST.`, `MDCCLXVII.`, `MISS LOUISA C****` — 4 asterisks)
  - `p0001` Blank verso (oval library stamp + pencil note omitted)
  - `p0002`–`p0004` `THE PREFACE.` (3 unnumbered pages; signatures `A 2`, `A 3`)
  - `p0005` Blank verso
  - `p0006`–`p0011` `THE CONTENTS OF THE FIRST VOLUME.` (6 unnumbered pages; Chap. I p. 1 – Chap. XXIII p. 229; JSON only)
  - `p0012` Chap. I opening (unnumbered p. `[1]`, sig. `VOL. I. B`): woodcut printer’s-flower headpiece (`p0012-1.jpg`), drop-head title `THE GENEROUS GUARDIAN: OR, THE HISTORY OF H. SAVILLE, Esq; and Miss C——.` (omitted), factotum drop initial `I` + `N`
  - `p0013`–`p0261` Printed pp. `2`–`250` (`printed_page = leaf_num - 11`), Chapters I–XXIII (with duplicate printed `Chap. V.` on pp. 29/33 and `Chap. IX.` on pp. 81/101), ending `p0261` p. `250` `End of the F<sc>irst</sc> V<sc>olume</sc>.`
- **Volume II (`p1000`–`p1205`, 206 leaves):**
  - `p1000` Title page (`VOLUME THE SECOND.`, `MDCCLXVII.`, JSON only)
  - `p1001` Blank verso (JSON only)
  - `p1002`–`p1005` `CONTENTS of VOL. II.` (4 unnumbered pages; Chap. I p. 1 – Chap. XXIX p. 193, Conclusion p. 196; JSON only)
  - `p1006` Chap. I opening (unnumbered p. `[1]`, sig. `VOL. II. B`, catchword `think`): woodcut printer’s-flower headpiece (`p1006-1.jpg`), drop-head title `THE HISTORY OF HORATIO and LOUISA.` (omitted), factotum drop initial `C` + `ONTRARY`
  - `p1007`–`p1205` Printed pp. `4`–`202` (`printed_page = leaf_num - 1003`, 100% continuous word-for-word from `p1006` catchword `think` → `p1007` `think abruptly to our subject.`; printer misnumbered `B1v` as `4` instead of `2`), Chapters I–XXIX (skipping `Chap. XXVI.`) + unheaded `Conclusion` (`p1199`, p. `196`, drop cap `A Few`), ending `p1205` p. `202` `FINIS.`

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), interior text-height / pixel-extent scan (0 short/torn/dark anomalies), perceptual-hash near-duplicate frame detector (0 duplicate frames in either volume), full-volume folio continuity OCR check, and 20 full-size leaves (`p0000`, `p0002`, `p0006`, `p0012`, `p0013`, `p0041`, `p0148`, `p0149`, `p0261`, `p1000`, `p1002`, `p1006`, `p1007`, `p1008`, `p1014`, `p1058`, `p1106`, `p1198`, `p1199`, `p1205`) checked 2026-12-08; problems: none apart from ~1.2 lines heavily obliterated in dark pen ink on Vol. I p. 108 (`p0119`), marked `[[gap]]`.

## Decisions
- Combined both volumes into a single digital edition (`Volume I` before `p0012`, `Volume II` before `p1006`); Vol. I title page opens the reading editions, while Vol. II title page (`p1000`–`p1001`) and both printed Tables of Contents (`p0006`–`p0011`, `p1002`–`p1005`) are preserved in JSON only.
- Title page prints four asterisks (`MISS LOUISA C****`) and uniform full-height capitals `MDCCLXVII.` in both Vol. I and Vol. II.
- Cropped `images/cover.jpg` (`562×1000`) from full-res Vol. I title page (`p0000`) and decorative printer’s-flower headpieces `images/p0012-1.jpg` (`600×184`) and `images/p1006-1.jpg` (`600×186`) (`ornaments` in `book.json`). Factotum drop-cap frames (`IN` on `p0012`, `CONTRARY` on `p1006`) are standard text drop caps, not images.
- Vol. I uses single quotation marks (`‘ … ’`) with left-margin running opening quotes; Vol. II uses double quotation marks (`“ … ”`) with left-margin running opening quotes. Both preserve their printed mark style while removing left-margin continuation repeats.
- `keep_hyphens`: `["p0151"]` (`waiting-woman`); all 16 unlisted + 59 settled page-break joins are single non-compound words.
- Stage 3 Flash review: 40 corrections applied (0 skipped); 2 unjudged inline-markup edits verified on scan and kept (`p0261` `End of the F<sc>irst</sc> V<sc>olume</sc>.`, `p1041` `<i>bravado</i>`); 8 false policy/layout Flash edits verified on scans and reverted (`p0012` repeated drop-head title, 6 full-cap drop-cap openings `p0002`/`p0006`/`p0022`/`p1067`/`p1078`/`p1087`, `p1000` uniform-cap `VOLUME THE SECOND.`).
- Stage 4 magnified scan-crop verification (6 crop panels, 68+ crops + full-page reads of front matter, verse, letters, footnotes, and endings):
  - 11 transcription / judge-override / layout fixes: `p0000` & `p1000` uniform-cap `MDCCLXVII.`, `p0039` `reasoing`→`reasoning` (full-page `p0039.jpg` confirmed `reaſon-`/`ing`), `p0108` `Forgive, my`→`Forgive my`, `p0116` `fee`→`see`, `p0119` `〓`→`[[gap]]`, `p1051` `welcomed, me`→`welcomed me`, `p1075` `left`→`lest`, `p1090` `crisis;`→`crisis,`, `p1114` `giye`→`give` (3× zoom showed `v` + ink speck), `p1137` removed kept catchword `performance.`.
  - 39 crop-verified `[[corr printed|corrected]]` 1767 printer’s errors (`p0020` `incraased`, `p0051` `easi’y`, `p0064` `tirement`, `p0069` `recompeneed`→`recompensed`, `p0083` `“`→`‘`, `p0107` `Forheaven’s`, `p0110` `blopdy`, `p0115` `”—“`→`’—‘`, `p0116` `company.`, `p0125` dropped catchword-turn `the` before `hint`, `p0135` `takecare`, `p0140` `insinutate`, `p0178` `sympatliy`, `p0182` `daugter`, `p0185` `”`→`’`, `p0187` `possture`, `p0188` `repea’ed`, `p0199` `cenfidence`, `p0216` `especìal`, `p0217` `contiually`, `p0222` `if say`→`if I say`, `p0244` `mame`, `p0256` `girl?’.`, `p1004` `Onr`, `p1007` `he`→`the`, `p1025` `your.`, `p1047` dropped catchword-turn `examination,` before `appears`, `p1072` `inteterest`, `p1083` `fled.`→`fled.”`, `p1088` `ofren`, `p1093` `on on`, `p1095` `affair.`→`affair.”`, `p1098` `method.`, `p1099` `as soon as soon`, `p1144` `naturnal`, `p1159` `smother-`→`smothered`, `p1192` `fiom`, `p1202` `inistress`).
  - Genuine 1767 spellings preserved untouched: `shew`, `surprize`, `chuse`, `reflexions`, `ecchoed`, `cotemporary`, `seperation`, `amasement`, `goal` (`p1204`), `commedian` (`p0154`), `eant` (`p0133`), `trinkums`, `resverie`, `criticks`, `satyrising`, `occular`, `complectioned`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, Drive cache, crops, batch prep) | 2026-12-08 | — | 468 (`0-261,1000-1205`) | 100% scan PASS; 13/13 parts uploaded to Drive folder `1EZeMm5lop1Qs4kgUf_VyWrNaPHEbaw0A`; 19 draft batches prepared |
| Stage 2 (draft + OCR fallback + normalize) | 2026-12-08 | Gemini Pro | 468 (444 direct + 24 `ocr_fallback.py` on `p1039`–`p1062`) | 0 skipped fallback patches; `check-draft` 468/468 complete; `normalize.py` updated 95 files; 19 Flash verify batches prepared |
| Stage 3 (second-pass verify + blind judge) | 2026-12-08 | Gemini Flash + Gemini Pro | 468 / 30 judge spots | Flash: 40 applied (0 skipped); 2 inline-markup confirmed, 8 false policy/layout edits reverted before judging; blind Pro judge: 30 spots → `{'draft': 7, 'verified': 23}` |
| Stage 4 (crops, `worddiff.py`, `[[corr]]`, `book.json`, Python preflight) | 2026-12-08 | — | 468 | 0 dropped lines/words in `worddiff.py` across both volumes; 68+ magnified crops verified; 11 fixes (`p0119` `[[gap]]`, 6 judge/shared overrides, `p1137` catchword) + 39 `[[corr]]`; `preflight.py --skip-epubcheck --skip-odt -v`: 0 to fix, 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-09 | `preflight PASS: generous-guardian-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 17, folios 1, quote-balance 2, contents 10, serial-commas 3 — tools@a4a3d059 2026-12-09` | Corpus sampled audits (`data/audits.json`) | First publication (106th novel); multi-volume HTML preview, Parts I–II nesting, `p0119` `[…]` gap, ornaments `p0012-1`/`p1006-1`, and IA page links for both volumes (`_1` `n0`–`n261`, `_2` `n6`–`n205`) verified; added to home-page cover carousel (`title`). |
| 2 | 2026-12-30 | `preflight PASS: generous-guardian-anon v2 — 0 to fix, 0 waived; to look at: hyphen-joins 17, folios 1, quote-balance 2, contents 10, rare-forms 1, serial-commas 3 — tools@03b611418 2026-12-30` | audit-029 | Restored printed semicolon after ‘countenance;’ on p. 245 (p0256). |
