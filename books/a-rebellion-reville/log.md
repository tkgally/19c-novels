# A Rebellion — F. Douglas Reville (1912)

IA: `P001531` (University of Alberta Libraries / Peel’s Prairie Provinces; 233 leaves).
Illustrator: Paul Giovanni Wickson (1860–1922).
Eligibility: re-checked 2026-12-29: not in `books/`, published 1912 in English, 233-leaf complete scan (`P001531_images.zip`, 1-bit single-page TIFFs) ending with `THE END.` on printed p. 198.
Google Drive cache: subfolder `a-rebellion-reville` (`1JcXpPdmcsqKWCaIF9uxuVYldJVsgWh-h`), 8 parts (55.5 MB).

## Status
Stage reached: Stage 4 complete, preflight PASS | Next step: `@verifier` pre-publication verification.

## Page map
- `p0000`: front cover (`A Rebellion / F. Douglas Reville`) — cropped to `images/cover.jpg`
- `p0001`: frontispiece (`DULCIE AND THE SQUIRE`) — cropped to `images/p0001-1.jpg` (shown after title page via `book.json` `"frontispiece": "p0001-1"`)
- `p0002`: title page (`A REBELLION / A Story of the Red River Uprising / By F. DOUGLAS REVILLE / Illustrated by PAUL WICKSON / HURLEY PRINTING CO. PUBLISHERS BRANTFORD, ONT.`)
- `p0003`: blank flyleaf/verso with handwritten library call number (`PS 8535 / E89 R4 / 166156 / REVILLE, FD`)
- `p0004`: dedication (`TO MY WIFE`)
- `p0005`: blank verso
- `p0006`–`p0007`: Prologue (unnumbered)
- `p0008`: blank verso
- `p0009`: copyright (`Copyright, Canada, 1912 / by F. DOUGLAS REVILLE`)
- `p0010`: Contents
- `p0011`: blank verso
- `p0012`: Illustrations list
- `p0013`: blank verso
- `p0014`: fly-title `REV. ALLERTON` (Ch. I)
- `p0015`: blank verso
- `p0016`–`p0227`: Chapters I–XVII (printed `[1]`–`[198]`), with chapter fly-title + blank verso leaves before chapters (marked `reading: false` in `book.json`) and 7 inserted plate leaves:
  - `p0060`: plate `THE INDIANS` (facing p. 44, rotated 90° CCW in scan -> rotated CW in `images/p0060-1.jpg`)
  - `p0070`: plate `THUNDER BAY` (facing p. 52, rotated 90° CCW -> `images/p0070-1.jpg`)
  - `p0084`: plate `AROUND THE CAMP FIRE` (facing p. 64, rotated 90° CCW -> `images/p0084-1.jpg`)
  - `p0106`: plate `BETWEEN THE LAKES` (facing p. 84, rotated 90° CCW -> `images/p0106-1.jpg`)
  - `p0138`: plate `AN APPROACH TO A BIG RAPID` (facing p. 114, rotated 90° CCW -> `images/p0138-1.jpg`)
  - `p0164`: plate `THE CHAPLAIN` (facing p. 138, upright -> `images/p0164-1.jpg`)
  - `p0204`: plate `PETE` (facing p. 176, upright -> `images/p0204-1.jpg`)
- `p0228`: plate (`FORT GARRY AT TIME OF REBELLION` -> `images/p0228-1.jpg`; `MAIN STREET, WINNIPEG, 1870` -> `images/p0228-2.jpg`)
- `p0229`: blank verso
- `p0230`: landscape plate (`BIRD’S EYE VIEW OF MAIN STREET, WINNIPEG, JULY, 1912`, rotated 90° CCW -> `images/p0230-1.jpg`)
- `p0231`: blank verso
- `p0232`: publisher colophon (`HURLEY PRINTING CO. / PUBLISHERS / BRANTFORD, ONT.`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 19+ full-size leaves inspected 2026-12-29; short-page scan returned `[]` (width 1095–2254, height 1837–3375); `_scandata.xml` has 0 `addToAccessFormats="false"` leaves (`hidden_leaves: []`). Problems: none.

## Decisions
- `P001531_images.zip` contains 233 single-page 1-bit TIFFs named `003-UOA-1906-05-07-001-single.tif`–`233-single.tif` (1-indexed), converted directly into `/tmp/novels/a-rebellion-reville/pages/p0000.jpg`–`p0232.jpg` matching `_scandata.xml` `leafNum` 0–232 (+ `leaves.json`).
- Landscape plates (`p0060`, `p0070`, `p0084`, `p0106`, `p0138`, `p0230`) were rotated 90° CW during cropping to display upright.
- All 12 crops in `wip/a-rebellion-reville/images/` inspected visually with `view_file` (longest side ≤ 1000 px, JPEG quality 75).
- Draft recitation blocks: 26 pages drafted directly by Gemini Pro (`p0001`–`p0015`, `p0017`–`p0024`, `p0029`–`p0031`); 206 pages (`p0016`, `p0025`–`p0028`, `p0032`–`p0232`) drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1 tesseract` + Gemini Pro JSONL corrections). 2 skipped patches (`p0063`, `p0175`) fixed manually against the scans.
- Judge spot checks on magnified crops (`crop_spot.py`):
  - `p0046`: stray speck after `days`, no comma -> edited to `days when`.
  - `p0129`: period confirmed after `Riel.` -> kept.
  - `p0174`: stray speck after `and`, no period -> kept `cow and other`.
- Chapter opening caps standardized to full capitals matching scan: `p0016` (`“AND, GENTLEMEN,`, drop-head `A REBELLION` removed) and `p0128` (`RIEL`).
- `keep_hyphens: ["p0040"]` (`mother-to-be`).
- 8 unmistakable printer’s errors corrected with `[[corr printed|corrected]]` after checking magnified crops: `p0006` (`icognita|incognita`), `p0047` (`semed|seemed`), `p0109` (`”|“`), `p0120` (`necesary|necessary`), `p0157` (`differnce|difference`), `p0161` (`refernce|reference`), `p0167` (`ammuniton|ammunition`), `p0214` (`younsters|youngsters`).
- Remaining `preflight` observe items checked and kept as printed: `heatless`, Pete’s dialect (`figurin`, `purpos`, `’riginal`, `gazin`), French `à`/`président` (`p0064`), deity capitals (`He`/`His` on `p0021`, `p0093`, `p0163`), printed quotes on `p0048`/`p0098`, and 2 two-item `serial-commas` false alarms.
- `worddiff.py` vs `P001531_djvu.txt`: `djvu=32427 ours=31428 flagged=30`; every flagged item checked (28 running heads/OCR speckle; `p0050` and `p0224` checked against full-size scans and verified complete word-for-word, 0 dropped lines).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-29 | — | 233 | TIFF→JPEG, 6 contact sheets, Drive cache (`1JcXpPdmcsqKWCaIF9uxuVYldJVsgWh-h`), 12 crops |
| Draft (direct) | 2026-12-29 | Gemini Pro | 26 | `p0001`–`p0015`, `p0017`–`p0024`, `p0029`–`p0031`; recitation filter blocked `p0016`, `p0025`–`p0028`, `p0032` |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro JSONL | 206 | `p0016`, `p0025`–`p0028`, `p0032`–`p0232`; 8 chunks; 2 skipped patches (`p0063`, `p0175`) fixed manually |
| Second pass | 2026-12-29 | Gemini Flash | 232 | 10 batches; 45 corrections applied, 0 skipped, 23 spots (`markup: 22, words: 6, punctuation: 17`) |
| Blind judge | 2026-12-29 | Gemini Pro | 22 (23 spots) | `{'verified': 17, 'draft': 6}`; 3 uncertain spots (`p0046`, `p0129`, `p0174`) checked on crops |
| Worddiff | 2026-12-29 | — | 232 | `djvu=32427 ours=31428 flagged=30`; 0 dropped lines |
| Preflight | 2026-12-30 | — | 232 | `preflight PASS: a-rebellion-reville v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 3, accents 2, rare-forms 5, serial-commas 2, missing-stop 3 — tools@edb65a137 2026-12-30` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: a-rebellion-reville v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 3, accents 2, rare-forms 5, serial-commas 2, missing-stop 3 — tools@edb65a137 2026-12-30` | — | Ready for verifier |
