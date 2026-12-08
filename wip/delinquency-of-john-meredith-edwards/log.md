# The Delinquency of John Meredith — Phil Edwards (1910)

IA: `P003416` (University of Alberta Libraries / Peel’s Prairie Provinces; 224 leaves, lossless 300 dpi CCITT Group 4 TIFFs in `P003416_images.zip`).
Eligibility: re-checked 2026-12-08:
1. Complete, high-resolution scan on IA (`P003416`, 224 leaves; zero gaps, zero duplicates, zero clipped text).
2. Original English (Canadian) novel published in 1910 (Toronto: The Musson Book Company, Limited; Foreword dated Emerson, Manitoba, October, 1910).
3. No free digital reading edition elsewhere (not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or quoted-phrase Google searches).
4. No post-1914 real print edition (only modern POD microform/scan facsimiles such as Legare Street / Classic Reprint).
5. Published before 1914 (1910).

## Status
Stage reached: Stage 2 complete (222/222 drafted & normalized: 15 direct Pro + 207 `ocr_fallback.py` Pro with 0 skipped patches; 9 Flash verify batches prepared) | Next step: Gemini Flash second-pass verification (`verify/batches/batch-01.md`..`batch-09.md`).

## Page map
- `p0000` front cloth cover (`THE DELINQUENCY of JOHN MEREDITH / PHIL. EDWARDS`; cropped to `images/cover.jpg`)
- `p0001` blank front flyleaf
- `p0002` title page (`THE DELINQUENCY OF JOHN MEREDITH / BY / PHIL. EDWARDS / TORONTO / THE MUSSON BOOK COMPANY / LIMITED`; handwritten library marginalia omitted)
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
- Typography: no drop caps, no illustrations or decorative ornaments, no small caps on chapter openings (regular indented prose); small caps appear in Foreword (`S<sc>ome</sc>`) and letter datelines/signatures (`p0083`–`p0084`); colon-dash (`:—`) used in letters; omit handwritten library notes on `p0002`–`p0003` and running head `A SOCIAL DELINQUENT`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-08 | Gemini Pro | `p0002`–`p0016` (15) | Hit 2 consecutive recitation blocks on `p0017`–`p0018`; fast-bailed cleanly. |
| Draft (`ocr_fallback.py`) | 2026-12-08 | Tesseract + Gemini Pro | `p0017`–`p0223` (207) | 7 parallel Pro JSONL correction batches; 1 quote mismatch in `p0222.corr` fixed and re-applied (0 skipped patches); 222/222 complete, 0 bad folios, 0 `〓`, normalized. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
