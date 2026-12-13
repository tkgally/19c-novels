# Juliet Grenville: Or, The History of the Human Heart — Henry Brooke (1774)

IA: `julietgrenvilleo01broo` (Vol. I, 308 leaves), `julietgrenvilleo02broo` (Vol. II, 288 leaves) — John Carter Brown Library (300 ppi, 596 leaves total).
Eligibility: re-checked 2026-12-13 — original English novel by Henry Brooke (1703?–1783), first published in London in 1774 (G. Robinson, 3 vols.), here the 1774 Philadelphia two-volume reprint (“Three Volumes in Two”, re-printed for John Sparhawk and John Dunlap; Evans 13178). Complete 300 ppi JCB Library scans with `_jp2.zip` for both volumes; no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or web search; no post-1914 trade/scholarly print edition (only Gale ECCO / Creative Media Partners / Hansebooks POD scan replicas). Published 1774 (before 1914) -> public domain rule met.

## Status
Stage reached: Stage 2 draft complete & normalized (569/569 leaves: 545 Pro direct + 24 `ocr_fallback.py`); 23 Stage 3 Flash verify batches prepared | Next step: Stage 3 Flash verification (`verify/batches/batch-01.md`–`batch-23.md`).

## Page map
- **Vol. I (`p0000`–`p0307`, 308 leaves; `hidden_leaves: [0, 307]`):**
  - `p0000` colour card · `p0001` plain worn dark leather front cover (no title lettering) · `p0002` front pastedown (Phrenakosmian Society bookplate) · `p0003`–`p0006` blank front flyleaves (`p0003` pencil note)
  - `p0007` Vol. I title page (`JULIET GRENVILLE: OR, THE HISTORY OF THE HUMAN HEART. THREE VOLUMES IN TWO. BY MR. BROOKE. VOL. I. / LONDON, PRINTED: PHILADELPHIA: RE-PRINTED FOR JOHN SPARHAWK, AND JOHN DUNLAP. / M DCC LXXIV.`) · `p0008` blank verso
  - `p0009`–`p0299` continuous narrative text, printed pp. [3]–293 (`printed_page = leaf - 6`; `p0009` opens with double rule + drop-head `JULIET GRENVILLE.`, no chapter divisions; `p0094` [p. 88] has a small paper abrasion obscuring ~4 words in line 13–14; `p0299` `[ 293 ]` ends `THE END OF THE FIRST VOLUME.`)
  - `p0300` blank verso of p. 293 (pencil `02-194`) · `p0301`–`p0304` blank rear flyleaves (`p0302` pencil bookseller note) · `p0305` rear pastedown (1809 Mary W. Porter / Harriet A. Clark gift bookplate, pencil call number `D774 B872j V. 1`) · `p0306` plain back cover · `p0307` rear colour card
- **Vol. II (`p1000`–`p1287`, 288 leaves; `hidden_leaves: [0, 287]`):**
  - `p1000` colour card · `p1001` plain dark leather front cover · `p1002` front pastedown (Phrenakosmian Library bookplate) · `p1003`–`p1006` blank front flyleaves (`p1003`, `p1005` pencil notes)
  - `p1007` Vol. II title page (`… VOL. II. … M DCC LXXIV.`) · `p1008` blank verso
  - `p1009`–`p1282` continuous narrative text, printed pp. [3]–276 (`printed_page = (leaf - 1000) - 6`, except `p1210` misprints folio `[ 104 ]` for `204`; `p1009` opens with double rule + drop-head `JULIET GRENVILLE.`, no chapter divisions; `p1282` `[ 276 ]` ends `THE END.`)
  - `p1283`–`p1284` blank rear flyleaf (recto/verso) · `p1285` rear pastedown (`D774 B872j V. 2`) · `p1286` plain back cover · `p1287` rear colour card

Note: IA `_scandata.xml` auto-incremented page numbers past the end of text (`294`–`299` onto Vol. I rear flyleaves/pastedown `p0300`–`p0305`; `277`–`279` onto Vol. II rear flyleaves/pastedown `p1283`–`p1285`). Actual printed text ends cleanly at Vol. I `[ 293 ]` (`p0299`) and Vol. II `[ 276 ]` (`p1282`).

Transcribed leaf set (569 leaves total: 565 text pages + 2 title pages + 2 blank versos):
- Vol. I: `p0007`–`p0299` (293 leaves)
- Vol. II: `p1007`–`p1282` (276 leaves)

Fallback pages (24 leaves drafted via `ocr_fallback.py` — local Tesseract OCR + Gemini Pro JSONL corrections, 0 skipped patches — after `batch-18` hit 2 consecutive recitation blocks on `p1140`–`p1141`): `p1140`–`p1163`.

Scan check: all 15 contact sheets (`sheet-01.jpg`–`sheet-15.jpg`), adaptive PIL pixel-extent height and ink-density scan across all 596 leaves, and 39 full-size leaves across both volumes (`p0001`, `p0007`–`p0011`, `p0050`, `p0094`, `p0150`, `p0189`, `p0235`, `p0238`, `p0244`, `p0246`, `p0298`–`p0305`, `p1007`–`p1010`, `p1023`, `p1156`–`p1157`, `p1208`–`p1210`, `p1217`, `p1247`, `p1276`, `p1279`–`p1283`) checked 2026-12-13; problems: minor paper abrasion on `p0094` (p. 88, ~4 words obscured, to be supplied from the 1774 London edition in Stage 4) and misprinted folio `[ 104 ]` for `204` on `p1210`; otherwise zero missing, duplicated, torn, clipped, or obscured leaves.

## Decisions
- Outer covers are plain dark leather without title lettering; Vol. I title page (`p0007`) cropped in full colour as `images/cover.jpg` (565×1000 px, visually verified). No illustrations, plates, or decorative ornaments in either volume.
- 1774 typography: long `ſ` → `s`; bracketed centered page numbers `[ 4 ]` transcribed as `[[page 4]]` (keeping misprinted `[[page 104]]` on `p1210`); bottom-right catchwords, printer’s signatures (`A 2`, `Vol. I. U`, `Vol. II. X`, etc.), drop-head running titles (`JULIET GRENVILLE.` on `p0009` and `p1009`), and repeated left-margin `“` running quotation marks on embedded letters/quotations omitted.
- No chapter divisions in either volume (continuous narrative within Vol. I and Vol. II, with frequent embedded letters, small-caps character names such as `J<sc>uliet</sc>`, `C<sc>ountess</sc>`, `G<sc>renville</sc>`, and brief verse quotations such as Milton on `p1208`).
- Recitation fallback (`ocr_fallback.py`): 24 pages (`p1140`–`p1163`) drafted via local Tesseract OCR + Gemini Pro JSONL corrections (`0` skipped patches); named here and to be named in `book.json` `notes_on_text`.
- Working page images cached in Google Drive subfolder `juliet-grenville-brooke` (`1Ze82E-lqibQreF92y1kPuep47zH9e-0G`, 17 parts, 129.0 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan inspection & Drive cache | 2026-12-13 | `juliet` | 596 (15 sheets + 39 full leaves + pixel scan) | Complete collation verified; 569 leaves to transcribe (`p0007-p0299,p1007-p1282`); 17 zip parts uploaded to Drive |
| Draft | 2026-12-13 | Gemini Pro + `ocr_fallback.py` | 569 (545 direct + 24 fallback `p1140`–`p1163`) | 23 batches + 1 fallback task; 0 skipped fallback patches; `normalize.py` updated 44 files; 0 folio errors (`p1210` verified printed `[ 104 ]`); 1 abrasion (`p0094` `〓〓〓`) |


## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
