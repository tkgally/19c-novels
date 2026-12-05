# Nelly Armstrong: A Story of the Day — Sarah R. Whitehead (1853)

IA: `nellyarmstrongst01whit` (Vol. I, 310 leaves, 500 ppi) and `nellyarmstrongst02whit` (Vol. II, 290 leaves, 500 ppi); University of Illinois Urbana-Champaign; 600 leaves total.
Eligibility: re-checked 2026-12-05: original English novel published anonymously (“By the Author of ‘Rose Douglas’”) in 1853 (London: Richard Bentley, 2 vols., first ed.; printed by Schulze and Co., 13, Poland Street). Complete 500 ppi UIUC scans on IA with `_jp2.zip` in both volumes; zero pagination gaps and zero internal `Delete` leaves in `_scandata.xml` and verified visually across all 15 contact sheets. Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or A Celebration of Women Writers. Web search and Open Library show only the 1853 edition and modern POD scan reprints (British Library Historical Print Editions, Palala Press / Creative Media Partners), no post-1914 trade/scholarly print edition or free digital reading text. Sarah Robertson Whitehead (1817–1875) died >70 years ago (Rule 5 met).

## Status
Stage reached: Stage 5 complete (570/570 leaves drafted by Pro, verified by Flash, judged by blind Pro, preflight `PASS` `tools@a6ddb548 2026-12-05`, blind Pro audit `29/30` = `97%` with `0` real errors, HTML preview inspected and clean) | Next step: Ready to publish (`publish.py nelly-armstrong-whitehead` + `carousel.py add nelly-armstrong-whitehead --kind title`).

## Page map
### Volume I (`nellyarmstrongst01whit`, offset 0, `p0000`–`p0309`, 310 leaves)
- `p0000`: Delete / blank board edge (hidden, omitted)
- `p0001`: Front cover (plain dark-bordered gray board, no title, omitted)
- `p0002`–`p0004`: Inside front board bookplate, library circulation slip, IA digitization notice (omitted)
- `p0005`: Half-title (`NELLY ARMSTRONG. / VOL. I.`)
- `p0006`: Verso of half-title (UIUC bookplate `823 / W5852n / v.1` -> blank in text)
- `p0007`: Title page (`NELLY ARMSTRONG: / A STORY OF THE DAY. / BY / THE AUTHOR OF “ROSE DOUGLAS.” / IN TWO VOLUMES. / VOL. I. / LONDON: / RICHARD BENTLEY, NEW BURLINGTON STREET. / 1853.`; pencil attribution omitted)
- `p0008`: Title page verso (`LONDON: / Printed by Schulze and Co., 13, Poland Street.`)
- `p0009`–`p0299`: Body text, pp. [1]–291 (constant offset `leaf = page + 8`):
  - `p0009` (p. [1]): Chapter I.
  - `p0045` (p. 37): Chapter II.
  - `p0066` (p. 58): Chapter III.
  - `p0080` (p. 72): Chapter IV.
  - `p0108` (p. 100): Chapter V.
  - `p0123` (p. 115): Chapter VI.
  - `p0141` (p. 133): Chapter VII.
  - `p0161` (p. 153): Chapter VIII.
  - `p0179` (p. 171): Chapter IX. (includes ballads “The Ancient Gentlewoman.” `p0194`–`p0198` and “A Song.” `p0201`–`p0203`)
  - `p0205` (p. 197): Chapter X. `THE MUIRLAND FARM.` (includes footnote `* Feast succeeding a burial.` on `p0238` p. 230)
  - `p0255` (p. 247): Chapter XI.
  - `p0274` (p. 266): Chapter XII.
  - `p0299` (p. 291): ends `END OF VOL. I.` + Schulze & Co. colophon
- `p0300`–`p0309`: Blank rear endpapers (`p0300`–`p0303`), rear cover with barcode (`p0304`), Delete (`p0305`), color/white cards (`p0306`–`p0309`) (omitted)

### Volume II (`nellyarmstrongst02whit`, offset 1000, `p1000`–`p1289`, 290 leaves)
- `p1000`: Delete / blank board edge (hidden, omitted)
- `p1001`: Front cover (plain board, omitted)
- `p1002`–`p1004`: Inside front board bookplate, library circulation slip, UIUC bookplate (omitted)
- `p1005`: Half-title (`NELLY ARMSTRONG. / VOL. II.`)
- `p1006`: Verso of half-title (IA digitization notice -> blank in text)
- `p1007`: Title page (`NELLY ARMSTRONG: / A STORY OF THE DAY. / BY / THE AUTHOR OF “ROSE DOUGLAS.” / IN TWO VOLUMES. / VOL. II. / LONDON: / RICHARD BENTLEY, NEW BURLINGTON STREET. / 1853.`) — verified `VOL. II.` on scan
- `p1008`: Title page verso (`LONDON: / Printed by Schulze and Co., 13, Poland Street.`)
- `p1009`–`p1279`: Body text, pp. [1]–271 (constant offset `leaf = 1000 + page + 8`):
  - `p1009` (p. [1]): Chapter I.
  - `p1029` (p. 21): Chapter II.
  - `p1067` (p. 59): Chapter III.
  - `p1094` (p. 86): Chapter IV. (includes poem “A Cry from the Wynds.” `p1130`–`p1134`)
  - `p1135` (p. 127): Chapter V.
  - `p1155` (p. 147): Chapter VI.
  - `p1192` (p. 184): Chapter VII.
  - `p1223` (p. 215): Chapter VIII.
  - `p1237` (p. 229): Chapter IX.
  - `p1273` (p. 265): Conclusion.
  - `p1279` (p. 271): ends `THE END.` + Schulze & Co. colophon
- `p1280`–`p1289`: Blank rear endpapers (`p1280`–`p1283`), rear cover with barcode (`p1284`), Delete (`p1285`), color/white cards (`p1286`–`p1289`) (omitted)

Scan check: all 15 contact sheets (`sheet-01.jpg`–`sheet-15.jpg`) and 18 full-size leaves (`p0001`, `p0005`–`p0011`, `p0194`, `p0205`, `p0238`, `p0299`, `p1005`, `p1007`, `p1009`, `p1130`, `p1273`, `p1279`) inspected 2026-12-05; problems: none (0 missing, duplicated, clipped, or obscured pages; 0 illustrations or ornaments).

## Decisions
- Cover image (`images/cover.jpg`, 556×1000) cropped from Volume I title page (`p0007`) because the outer library boards are plain and untitled. Carousel recommendation: `--kind title`.
- Combined Volumes I and II as a single digital volume with Vol. I title page opening the reading editions, Vol. I half-title and Vol. II front matter marked `reading: false`, and `parts` dividing `Volume I` (`before: p0009`) and `Volume II` (`before: p1009`).
- Transcribed leaf range: `p0005-p0299,p1005-p1279` (570 leaves).
- Drop-head running title `NELLY ARMSTRONG.` and horizontal rule above `CHAPTER I.` on `p0009` and `p1009` are omitted per repository conventions.
- Drive cache uploaded to subfolder `nelly-armstrong-whitehead` (`1QqaK7YmRwJzzuhpkPCU1chROErZ9XVpt`, 9 parts, 65.4 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-05 | Gemini Pro (23 batches) | 570 (`p0005`–`p0299`, `p1005`–`p1279`) | 0 recitation blocks; `check-draft` 570/570; `normalize.py` changed 191 files; early `worddiff.py` 0 dropped lines across both vols. |
| Verify | 2026-12-05 | Gemini Flash (23 batches) | 570 (`p0005`–`p0299`, `p1005`–`p1279`) | 5 changes (`0` skipped): `p0068` (`[[cont]]` added), `p0149` (paragraph break), `p1107` (`yourself`→`yoursell`), `p1163` (`[[cont]]` removal overturned on scan), `p1203` (`[[cont]]` removed). |
| Judge | 2026-12-05 | Gemini Pro (blind A/B) | 1 spot on 1 page (`p1107`) | `0` draft / `1` verified (`p1107` Scots `yoursell`). |
| Stage 4 | 2026-12-05 | Scan crops + preflight + HTML preview | 570 | Final `worddiff.py` across 78,563 words (`43,659` Vol. I + `34,904` Vol. II) confirmed `0` dropped lines; `15` `[[corr]]` marks across 13 pages (incl. incidental `p0206` `[[corr garder|garden]]` verified on 4× scan crop); `1` `keep_hyphens` (`p0184`); all preflight `look` lists verified (framed Ch. X quotes `p0205`/`p0252`, Scots `rare-forms`, reverential `He`/`His`, rhetorical `p1187`→`p1188` `lang, lang`, `p0093` `à`); built HTML preview inspected (title page, Vol. I & II parts/TOC, chapter openings, verse stanzas, footnote, display controls). |
| Audit | 2026-12-05 | Gemini Pro (blind `audit_sample.py`) | 6 (`p0043`, `p0172`, `p0239`, `p1010`, `p1038`, `p1077`) | `29/30` (`97%`) recall (capital `4/4`, dropped word `6/6`, letter `6/6`, modernized `2/2`, punctuation `6/6`, real word `5/6`); `0` candidates / `0` real errors. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-05 | `preflight PASS: nelly-armstrong-whitehead v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 1, quote-balance 2, accents 1, rare-forms 8, serial-commas 1, missing-stop 9, catchwords 1 — tools@a6ddb548 2026-12-05` | 6 pp (`p0043`, `p0172`, `p0239`, `p1010`, `p1038`, `p1077`), `29/30` (`97%`), `0` real errors, `0` fixed | First publication; 570 transcribed leaves (incl. 2 blank half-title versos), 25 reading divisions (27 total), 15 `[[corr]]`, 0 `[[supplied]]`, 0 `[[gap]]`, 0 `〓`, 0 fallback pages; cover cropped from Vol. I title page (`--kind title`). |
