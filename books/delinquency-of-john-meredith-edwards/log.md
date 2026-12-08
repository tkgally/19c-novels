# The Delinquency of John Meredith — Phil Edwards (1910)

IA: `P003416` (University of Alberta Libraries / Peel’s Prairie Provinces; 224 leaves, lossless 300 dpi CCITT Group 4 TIFFs in `P003416_images.zip`).
Eligibility: re-checked 2026-12-08:
1. Complete, high-resolution scan on IA (`P003416`, 224 leaves; zero gaps, zero duplicates, zero clipped text).
2. Original English (Canadian) novel published in 1910 (Toronto: The Musson Book Company, Limited; Foreword dated Emerson, Manitoba, October, 1910).
3. No free digital reading edition elsewhere (not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or quoted-phrase Google searches).
4. No post-1914 real print edition (only modern POD microform/scan facsimiles such as Legare Street / Classic Reprint).
5. Published before 1914 (1910).

## Status
Stage reached: Stage 4 complete (all Python preflight checks pass with 0 to fix / 0 waived, `worddiff.py` 0 dropped words, all 16 `[[corr]]` & 5 transcription fixes verified on magnified scan crops, `book.json` finalized) | Next step: full `preflight.py` (incl. `epubcheck` + LibreOffice ODT), HTML visual inspection, and `publish.py`.

## Page map
- `p0000` front cloth cover (`THE DELINQUENCY of JOHN MEREDITH / PHIL. EDWARDS`; cropped to `images/cover.jpg`)
- `p0001` blank front flyleaf
- `p0002` title page (`THE DELINQUENCY OF JOHN MEREDITH / BY / PHIL, EDWARDS / TORONTO / THE MUSSON BOOK COMPANY / LIMITED`; handwritten library marginalia omitted)
- `p0003` copyright page (`Copyrighted, Canada, 1910 / The Musson Book Company, Limited.`; handwritten call number `BR 1725 / M47 / E39` omitted)
- `p0004` Foreword (`FOREWORD.`, signed `Emerson, Manitoba, October, 1910.`)
- `p0005` blank verso
- `p0006` half-title (`THE DELINQUENCY OF JOHN MEREDITH`)
- `p0007` blank verso
- `p0008`–`p0223` printed pp. 9–224 (exact `leaf_num + 1 = printed_page` throughout; running head `A SOCIAL DELINQUENT`; 39 chapters, ending p. 224 `I can never forget. / THE END.`):
  - `p0008` Ch. I (p. 9, with drop-head title `The Delinquency of John Meredith` + rule)
  - `p0011` Ch. II (p. 12) · `p0015` Ch. III (p. 16) · `p0019` Ch. IV (p. 20) · `p0021` Ch. V (p. 22)
  - `p0025` Ch. VI (p. 26) · `p0028` Ch. VII (p. 29) · `p0032` Ch. VIII (p. 33) · `p0036` Ch. IX (p. 37)
  - `p0042` Ch. X (p. 43) · `p0051` Ch. XI (p. 52) · `p0059` Ch. XII (p. 60) · `p0063` Ch. XIII (p. 64)
  - `p0067` Ch. XIV (p. 68) · `p0076` Ch. XV (p. 77) · `p0081` Ch. XVI (p. 82) · `p0090` Ch. XVII (p. 91)
  - `p0102` Ch. XVIII (p. 103) · `p0107` Ch. XIX (p. 108) · `p0116` Ch. XX (p. 117) · `p0118` Ch. XXI (p. 119)
  - `p0123` Ch. XXII (p. 124) · `p0130` Ch. XXIII (p. 131) · `p0136` Ch. XXIV (p. 137) · `p0140` Ch. XXV (p. 141)
  - `p0148` Ch. XXVI (p. 149) · `p0151` Ch. XXVII (p. 152) · `p0156` Ch. XXVIII (p. 157) · `p0165` Ch. XXIX (p. 166)
  - `p0173` Ch. XXX (p. 174) · `p0181` Ch. XXXI (p. 182) · `p0188` Ch. XXXII (p. 189) · `p0191` Ch. XXXIII (p. 192)
  - `p0195` Ch. XXXIV (p. 196) · `p0199` Ch. XXXV (p. 200) · `p0203` Ch. XXXVI (p. 204) · `p0208` Ch. XXXVII (p. 209)
  - `p0212` Ch. XXXVIII (p. 213) · `p0217` Ch. XXXIX (p. 218) · `p0223` p. 224 (`THE END.`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), full PIL pixel-extent scan across all 224 leaves, and 16 full-size leaves (`p0000`, `p0002`, `p0003`, `p0004`, `p0006`, `p0008`, `p0032`, `p0051`, `p0083`, `p0084`, `p0099`, `p0147`, `p0148`, `p0190`, `p0213`, `p0223`) inspected 2026-12-08; problems: none. Note: `P003416_images.zip` stores the lossless 300 dpi 1-bit Group 4 TIFFs under Peel filenames (`003-ALB-1916-10-29-001-single.tif`..`224-single.tif`, exact 1:1 dimension match to `P003416_scandata.xml` `leafNum` 0..223), which `prep_pages.py`’s `_\d{4}` regex did not match; converted directly from `P003416_images.zip` into `p0000.jpg`..`p0223.jpg` at 1800px height, greyscale, JPEG quality 72 with `leaves.json` matching `prep_pages.py`’s exact schema.

## Decisions
- Cover image (`images/cover.jpg`, 624×1000 px): cropped from full-res `p0000` (clean black cloth cover with clearly legible white-framed title and author; title page `p0002` has handwritten library marginalia).
- Transcription page range: `2-223` (222 leaves: title page through p. 224 `THE END.`, excluding outer cover `p0000` and blank front flyleaf `p0001`).
- Setting corrected from initial queue note: actual text is set in rural Ontario (Forresthill and Beecher’s Point on the Cedar River; 5 explicit mentions of Ontario); only the author’s Foreword is dated from Emerson, Manitoba.
- Typography: no drop caps, no illustrations or decorative ornaments, no small caps on chapter openings; small caps appear in Foreword (`S<sc>ome</sc>`) and letter datelines/signatures (`p0083`–`p0085`); `p0223` `THE END.` reverted from `T<sc>he</sc> E<sc>nd</sc>.` back to plain uniform-height `THE END.` after 3× crop verification.
- Stage 4 crop-verified edits (5 transcription/layout fixes + 16 `[[corr]]` printer’s errors):
  - Transcription/layout fixes: `p0002` title page lines split as printed (`BY` / `PHIL. EDWARDS` and `THE MUSSON BOOK COMPANY` / `LIMITED`); `p0056` straight apostrophe `Schmidt's` → `Schmidt’s`; `p0085` stray ink speck below baseline (`concerning, myself` → `concerning myself`, confirmed on 6× zoom); `p0213` joined flush-left `“Our Father, which.” . . . .` into preceding paragraph; `p0223` reverted `T<sc>he</sc> E<sc>nd</sc>.` → `THE END.`.
  - Printer’s errors marked `[[corr printed|corrected]]` (16, all verified on 3× crops): `p0002` `PHIL,|PHIL.`, `p0031` `m|my`, `p0047` `—|—”`, `p0048` `felllow-passengers|fellow-passengers`, `p0074` `produecd|produced`, `p0081` `not|no`, `p0083` `illliam|illiam`, `p0085` `possilbe|possible`, `p0111` `won‘t|won’t`, `p0163` `well.|well.”`, `p0190` `recieved|received`, `p0198` `permision|permission`, `p0209` `that|than`, `p0212` `by|my`, `p0215` `pitiously|piteously`, `p0222` `consin’s|cousin’s`.
  - Authorial/genuine forms kept untouched after scan check: `p0040` `toot toot`, `p0060` `Forestville` (variant of `Forresthill`).
  - `keep_hyphens`: none needed (all 15 page-break hyphen joins are non-compound words).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-08 | Gemini Pro | `p0002`–`p0016` (15) | Hit 2 consecutive recitation blocks on `p0017`–`p0018`; fast-bailed cleanly. |
| Draft (`ocr_fallback.py`) | 2026-12-08 | Tesseract + Gemini Pro | `p0017`–`p0223` (207) | 7 parallel Pro JSONL correction batches; 1 quote mismatch in `p0222.corr` fixed and re-applied (0 skipped patches); 222/222 complete, 0 bad folios, 0 `〓`, normalized. |
| Second pass | 2026-12-08 | Gemini Flash | `p0002`–`p0223` (222) | 9 batches; `apply-verify`: 2 corrections applied, 0 skipped, 0 unapplied, 0 `[[cont]]`/inline-markup changes, 0 length outliers. |
| Blind judge | 2026-12-08 | Gemini Pro | 2 spots on 2 pages | `{'verified': 2}` (`p0074` `produecd`, `p0223` `T<sc>he</sc> E<sc>nd</sc>.`); 3× crop confirmed `p0074` `produecd` (marked `[[corr]]`) and reverted `p0223` to uniform-height `THE END.`. |
| Stage 4 verification | 2026-12-08 | Crop checks + `worddiff.py` + `preflight.py` | 222 | `worddiff.py`: 0 dropped words (all 50 `--min-net 3` flags are running head `A SOCIAL DELINQUENT`, Ch. I drop-head, or cover/marginalia). Full 100-book corpus typo/quote scan + 19 magnified scan crops → 5 transcription/layout fixes + 16 `[[corr]]`. Spot-read front matter (`p0002`–`p0008`), letters (`p0083`–`p0085`), verse (`p0213`), and final page (`p0223`). Compiled: 42 divisions (41 reading), 42,140 reading words. Python `preflight.py --skip-epubcheck --skip-odt`: 0 to fix, 0 waived. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: delinquency-of-john-meredith-edwards v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, rare-forms 1, serial-commas 1 — tools@cacc4e5a 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (102nd published novel); HTML visually verified (`index.html`, `01.html`, `02.html`, `03.html`, `18.html`, `40.html`, `41.html`); `carousel.py add --kind cover`. |
